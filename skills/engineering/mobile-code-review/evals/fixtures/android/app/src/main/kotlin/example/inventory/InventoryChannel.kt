package example.inventory

import io.flutter.plugin.common.BinaryMessenger
import io.flutter.plugin.common.MethodChannel

fun registerInventoryChannel(messenger: BinaryMessenger) {
    MethodChannel(messenger, "example/inventory").setMethodCallHandler { call, result ->
        when (call.method) {
            "readCount" -> result.success(42)
            else -> result.notImplemented()
        }
    }
}
