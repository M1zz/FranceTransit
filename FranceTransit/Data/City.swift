import MapKit
import SwiftUI

/// 이 앱이 다루는 도시. 화면 코드는 길찾기 시리즈가 같고 여기만 다르다.
enum City {
    struct Fear {
        let symbol: String
        let text: LocalizedStringKey
    }

    static let appName: LocalizedStringKey = "프랑스길찾기"
    static let fearsTitle: LocalizedStringKey = "파리에서 헷갈리는 것"
    /// 이 도시에서 처음 타는 사람이 무서워하는 것 (조사로 확인하기 전의 가정). 앱이 하나씩 답해야 할 목록이다.
    static let fears: [Fear] = [
        Fear(symbol: "list.bullet.rectangle", text: "RER은 열차마다 서는 역이 달라요"),
        Fear(symbol: "arrow.triangle.branch", text: "같은 노선이 중간에 갈라져요"),
        Fear(symbol: "ticket", text: "표는 나갈 때까지 갖고 있어야 해요"),
        Fear(symbol: "airplane", text: "시내와 공항은 표가 달라요"),
    ]
    /// 자료를 쓰는 조건으로 보여야 하는 출처 표시.
    static let credit = "Map data from OpenStreetMap, © OpenStreetMap contributors, available under the Open Database License (openstreetmap.org/copyright)."
    static let region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 48.8566, longitude: 2.3522),
        span: MKCoordinateSpan(latitudeDelta: 0.16, longitudeDelta: 0.16))
}
