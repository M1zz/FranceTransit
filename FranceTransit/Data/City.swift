import MapKit
import SwiftUI

/// 이 앱이 다루는 도시. 화면 코드는 길찾기 시리즈가 같고 여기만 다르다.
enum City {
    struct Fear {
        let symbol: String
        let text: LocalizedStringKey
    }

    /// 역 이름을 몰라도 고를 수 있는 곳: 공항과 여행자가 많이 가는 곳. `id` 는 내릴 역.
    struct Place {
        let id: String
        let symbol: String
        let name: LocalizedStringResource
    }

    /// 처음 타는 사람 안내의 한 단계.
    struct GuideStep {
        let symbol: String
        let title: LocalizedStringKey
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
    static let guideTitle: LocalizedStringKey = "파리 지하철 처음 타기"
    /// 이 나라에 처음 온 사람이 타기 전에 알아야 하는 것. 요금처럼 자주 바뀌는 숫자는 적지 않는다.
    static let guide: [GuideStep] = [
        GuideStep(symbol: "ticket", title: "표는 역의 기계나 휴대폰으로 사요",
                  text: "종이 표 대신 Navigo Easy 카드나 휴대폰에 표를 담아 씁니다. 개찰구의 보라색 판에 대면 들어갑니다."),
        GuideStep(symbol: "checkmark.seal", title: "표는 나갈 때까지 가지고 있어요",
                  text: "안에서도 검표원이 표를 확인합니다. RER 은 나갈 때 개찰구에서 한 번 더 찍어야 합니다."),
        GuideStep(symbol: "safari", title: "Direction 뒤의 이름이 가는 방향이에요",
                  text: "파리는 방향을 노선의 종점 이름으로 적습니다. 이 앱이 알려 주는 행선지와 같은 Direction 을 따라가세요."),
        GuideStep(symbol: "door.left.hand.open", title: "문을 직접 여는 열차가 있어요",
                  text: "오래된 열차는 손잡이를 올리거나 단추를 눌러야 문이 열립니다."),
        GuideStep(symbol: "list.bullet.rectangle", title: "RER 은 서는 역을 화면에서 확인해요",
                  text: "같은 승강장에 서는 역이 다른 열차가 옵니다. 승강장 화면에 내릴 역이 켜져 있는지 보세요."),
        GuideStep(symbol: "rectangle.portrait.and.arrow.right", title: "Sortie 는 나가는 곳이에요",
                  text: "Correspondance 는 갈아타는 곳입니다. 노선 번호와 색을 따라가세요."),
        GuideStep(symbol: "airplane", title: "공항은 표가 따로예요",
                  text: "샤를 드골 공항과 오를리 공항을 오갈 때는 공항용 표가 필요합니다."),
    ]
    static let places: [Place] = [
        Place(id: "aeroportcharlesdegaulle1", symbol: "airplane", name: "샤를 드골 공항 1, 3 터미널"),
        Place(id: "aeroportcharlesdegaulle2tgv", symbol: "airplane", name: "샤를 드골 공항 2 터미널"),
        Place(id: "aeroportdorly", symbol: "airplane", name: "오를리 공항"),
        Place(id: "garedunord", symbol: "train.side.front.car", name: "유로스타 타는 곳 (파리 북역)"),
        Place(id: "birhakeim", symbol: "building.columns", name: "에펠탑"),
        Place(id: "trocadero", symbol: "camera", name: "에펠탑이 잘 보이는 곳 (트로카데로)"),
        Place(id: "palaisroyalmuseedulouvre", symbol: "building.columns", name: "루브르 박물관"),
        Place(id: "charlesdegaulleetoile", symbol: "building.columns", name: "개선문, 샹젤리제"),
        Place(id: "cite", symbol: "building.columns", name: "노트르담 대성당"),
        Place(id: "anvers", symbol: "building.columns", name: "몽마르트르, 사크레쾨르 성당"),
        Place(id: "opera", symbol: "building.columns", name: "오페라 가르니에"),
        Place(id: "versailleschateaurivegauche", symbol: "crown", name: "베르사유 궁전"),
        Place(id: "marnelavalleechessy", symbol: "sparkles", name: "디즈니랜드 파리"),
    ]
    /// 자료를 쓰는 조건으로 보여야 하는 출처 표시.
    static let credit = "Map data from OpenStreetMap, © OpenStreetMap contributors, available under the Open Database License (openstreetmap.org/copyright)."
    static let region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 48.8566, longitude: 2.3522),
        span: MKCoordinateSpan(latitudeDelta: 0.16, longitudeDelta: 0.16))
}
