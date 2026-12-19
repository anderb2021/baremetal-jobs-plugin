import XCTest
@testable import FocusCount

final class HostedTests: XCTestCase {
    func testProgress() {
        XCTAssertEqual(Goal.remaining(0), 4)
        XCTAssertEqual(Goal.remaining(3), 1)
    }

    func testGoalClampsAtZero() {
        XCTAssertEqual(Goal.remaining(4), 0)
        XCTAssertEqual(Goal.remaining(5), 0)
    }
}
