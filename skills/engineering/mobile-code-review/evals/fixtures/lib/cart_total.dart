import 'package:flutter/widgets.dart';

class CartTotal extends StatelessWidget {
  const CartTotal({super.key, required this.count});

  final int count;

  @override
  Widget build(BuildContext context) {
    return Text('Items: $count', key: const ValueKey('cart-total'));
  }
}
