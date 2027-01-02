import SwiftUI
import LeeoKit

@main
struct FranceTransitApp: App {
    init() {
        // 맨 먼저: 실행 횟수 · 크래시 진단 · 사용 통계
        LeeoKit.bootstrap(FranceTransitSpec.self)
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                .leeoCelebrations(appName: FranceTransitSpec.displayName)
                // 보낸 의견에 답장이 오면 앱을 열 때 알려 준다
                .leeoFeedbackReplyNotice(FranceTransitSpec.self)
        }
    }
}
