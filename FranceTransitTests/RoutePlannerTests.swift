import XCTest
@testable import FranceTransit

/// 길찾기가 지켜야 하는 것: 찾은 길은 실제로 이어져 있고, 탈 열차의 행선지를 말한다.
final class RoutePlannerTests: XCTestCase {
    private let network = Network.shared
    private lazy var planner = RoutePlanner(network: network)

    func testEveryStopIsAKnownStation() {
        XCTAssertFalse(network.lines.isEmpty)
        for line in network.lines {
            XCTAssertFalse(line.patterns.isEmpty, line.id)
            for pattern in line.patterns {
                XCTAssertGreaterThan(pattern.stops.count, 1, line.id)
                for id in pattern.stops { XCTAssertNotNil(network.station(id), "\(line.id) \(id)") }
            }
        }
        for station in network.stations { XCTAssertFalse(network.lines(at: station).isEmpty, station.name) }
    }

    /// 공항과 가 볼 곳은 모두 실제 역이어야 고를 수 있다.
    func testPlacesAreKnownStations() {
        XCTAssertFalse(City.places.isEmpty)
        XCTAssertEqual(Set(City.places.map(\.id)).count, City.places.count)
        for place in City.places { XCTAssertNotNil(network.station(place.id), place.id) }
        XCTAssertEqual(Set(City.guide.map(\.symbol)).count, City.guide.count)
    }

    /// 읽는 소리 자료는 언어마다 모든 역을 담고, 중국어는 간체와 번체를 가려 고른다.
    func testReadingsCoverEveryStation() {
        let bundle = Bundle(for: Network.self)
        for language in ["ko", "ja", "zh-Hans", "zh-Hant-TW"] {
            let readings = Network.readings(in: bundle, languages: [language])
            for station in network.stations { XCTAssertFalse((readings[station.id] ?? "").isEmpty, "\(language) \(station.name)") }
        }
        XCTAssertNotEqual(Network.readings(in: bundle, languages: ["zh-Hans"]), Network.readings(in: bundle, languages: ["zh-Hant"]))
    }

    func testKnownTripIsFound() throws {
        let from = try XCTUnwrap(network.station("abbesses")), to = try XCTUnwrap(network.station("versailleschateaurivegauche"))
        let routes = planner.routes(from: from, to: to)
        XCTAssertFalse(routes.isEmpty)
        XCTAssertEqual(routes.first?.minutes, routes.map(\.minutes).min())
        XCTAssertTrue(planner.routes(from: from, to: from).isEmpty)
    }

    /// 역을 고르게 뽑아 길을 찾고, 길마다 끊긴 데가 없는지 본다.
    func testRoutesAreConnected() {
        let stations = network.stations
        let step = max(1, stations.count / 12)
        let sample = stride(from: 0, to: stations.count, by: step).map { stations[$0] }
        var found = 0
        for from in sample {
            for to in sample where from.group != to.group {
                let routes = planner.routes(from: from, to: to)
                XCTAssertEqual(Set(routes.map(\.id)).count, routes.count, "같은 길이 두 번 나온다: \(from.name) → \(to.name)")
                for route in routes {
                    found += 1
                    let label = "\(from.name) → \(to.name)"
                    XCTAssertEqual(route.rides.first?.boarding.group, from.group, label)
                    XCTAssertEqual(route.rides.last?.alighting.group, to.group, label)
                    for (a, b) in zip(route.rides, route.rides.dropFirst()) {
                        XCTAssertEqual(a.alighting.group, b.boarding.group, label)
                    }
                    for ride in route.rides {
                        XCTAssertFalse(ride.towards.isEmpty, label)
                        XCTAssertGreaterThan(ride.stops.count, 1, label)
                        XCTAssertTrue(runs(ride), "\(label): \(ride.line.id)")
                    }
                }
            }
        }
        XCTAssertGreaterThan(found, sample.count)
    }

    /// 고른 역에 서는 노선으로 갈 수 있으면 그 역에서 타고, 옆 역에서 타거나 내리면 걷는다고 말한다.
    func testChosenStationsAreKeptOrExplained() throws {
        let eiffel = try XCTUnwrap(network.station("birhakeim")), louvre = try XCTUnwrap(network.station("palaisroyalmuseedulouvre"))
        let direct = try XCTUnwrap(planner.routes(from: eiffel, to: louvre).first)
        XCTAssertNil(direct.walkToBoard)
        XCTAssertFalse(direct.walksAtEnd)
        for from in network.stations where from.group != louvre.group && network.stations.contains(where: { $0 != from && $0.group == from.group }) {
            for (a, b) in [(from, louvre), (louvre, from)] {
                for route in planner.routes(from: a, to: b) {
                    XCTAssertEqual(route.from, a)
                    XCTAssertEqual(route.to, b)
                    XCTAssertEqual(route.walkToBoard == nil, route.rides[0].boarding == a, a.name)
                    XCTAssertEqual(route.walksAtEnd, route.rides[route.rides.count - 1].alighting != b, b.name)
                }
            }
        }
    }

    /// 10호선 서쪽 고리는 한 방향으로만 돈다: Mirabeau 에서 불로뉴 쪽으로 바로 갈 수 없다.
    func testLoopRunsOneWay() throws {
        let mirabeau = try XCTUnwrap(network.stations.first { $0.name == "Mirabeau" })
        let boulogne = try XCTUnwrap(network.stations.first { $0.name == "Boulogne - Pont de Saint-Cloud" })
        XCTAssertNil(planner.ride(on: "10", from: mirabeau, to: boulogne))
        XCTAssertNotNil(planner.ride(on: "10", from: boulogne, to: mirabeau))
    }

    /// 실제 전광판 사진에서 읽은 행선지로 (위키미디어 공용):
    /// File:Paris_Metro_-_Ligne_1_-_Palais_Royal_-_SIEL.jpg "Château de Vincennes",
    /// File:Metro_de_Paris_-_Ligne_13_-_Miromesnil_-_SIEL.jpg "Saint-Denis", "Asnières Gennevilliers"
    func testRealBoardDestinations() throws {
        let one = try ride("palaisroyalmuseedulouvre", "chateaudevincennes", line: "1")
        XCTAssertEqual(one.towards, ["Château de Vincennes"])
        XCTAssertTrue(one.takes(sign: "Château de Vincennes"))
        XCTAssertFalse(one.takes(sign: "La Défense - Grande Arche"))
        // 13호선은 북쪽에서 둘로 갈린다: Miromesnil 에서 Saint-Denis 로 가려면 그 갈래 열차만
        let north = try ride("miromesnil", "saintdenisuniversite", line: "13")
        XCTAssertEqual(north.towards, ["Saint-Denis - Université"])
        XCTAssertFalse(north.takes(sign: "Asnières-Gennevilliers-Les Courtilles"))
    }
    /// 이 노선을 한 번 타고 가는 구간.
    private func ride(_ from: String, _ to: String, line: String) throws -> Ride {
        let a = try XCTUnwrap(network.station(from)), b = try XCTUnwrap(network.station(to))
        return try XCTUnwrap(planner.ride(on: line, from: a, to: b))
    }

    /// 탄 구간이 그 노선의 한 갈래 위에 순서대로 놓여 있는가.
    private func runs(_ ride: Ride) -> Bool {
        let ids = ride.stops.map(\.id)
        return ride.line.patterns.contains { pattern in
            (ride.line.isOneWay(pattern) ? [pattern.stops] : [pattern.stops, pattern.stops.reversed()]).contains { stops in
                guard let start = stops.firstIndex(of: ids[0]), start + ids.count <= stops.count else { return false }
                return Array(stops[start..<start + ids.count]) == ids
            }
        }
    }
}
