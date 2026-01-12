import 'package:flutter/material.dart';
import '../features/ai/ai_chat_screen.dart';

class FloatingAIButton extends StatelessWidget {
  final Color? backgroundColor;
  final Color? iconColor;
  final String? tooltip;

  const FloatingAIButton({
    super.key,
    this.backgroundColor,
    this.iconColor,
    this.tooltip,
  });

  @override
  Widget build(BuildContext context) {
    return FloatingActionButton(
      onPressed: () {
        Navigator.push(
          context,
          MaterialPageRoute(builder: (_) => const AIChatScreen()),
        );
      },
      backgroundColor: backgroundColor ?? Theme.of(context).primaryColor,
      child: Icon(
        Icons.smart_toy,
        color: iconColor ?? Colors.white,
      ),
      tooltip: tooltip ?? 'AI Assistant',
    );
  }
}