final class ResultsStore {
    var onUpdate: (([String]) -> Void)?

    func replace(with rows: [String]) {
        onUpdate?(rows)
    }
}

final class ResultsViewModel {
    private let store: ResultsStore
    private(set) var rows: [String] = []

    init(store: ResultsStore) {
        self.store = store
        store.onUpdate = { [weak self] rows in
            self?.rows = rows
        }
    }

    deinit {
        store.onUpdate = nil
    }
}
