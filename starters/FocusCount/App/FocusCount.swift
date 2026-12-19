import SwiftUI

enum Goal {
    static func remaining(_ done: Int) -> Int { max(0, 4 - done) }
}

@main
struct FocusCountApp: App {
    @State private var completed = 0

    var body: some Scene {
        WindowGroup {
            VStack(spacing: 20) {
                Text("Focus sessions").font(.title.bold())
                ProgressView(value: Double(completed), total: 4)
                Text(Goal.remaining(completed) == 0 ? "Goal reached" : "\(Goal.remaining(completed)) left")
                Button("Finish session") { completed += 1 }
                    .buttonStyle(.borderedProminent)
                    .disabled(completed >= 4)
                Button("Reset") { completed = 0 }
            }.padding(32)
        }
    }
}
