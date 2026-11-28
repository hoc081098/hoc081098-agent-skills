import 'package:flutter/services.dart';

class InventoryBridge {
  const InventoryBridge();

  static const _channel = MethodChannel('example/inventory');

  Future<int?> readCount() {
    return _channel.invokeMethod<int>('readCount');
  }
}
