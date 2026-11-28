import Flutter

func registerInventoryChannel(messenger: FlutterBinaryMessenger) {
    let channel = FlutterMethodChannel(name: "example/inventory", binaryMessenger: messenger)
    channel.setMethodCallHandler { call, result in
        switch call.method {
        case "readCount":
            result(42)
        default:
            result(FlutterMethodNotImplemented)
        }
    }
}
