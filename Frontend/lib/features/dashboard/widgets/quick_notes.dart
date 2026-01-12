import 'package:flutter/material.dart';

class QuickNotesPanel extends StatefulWidget {
  const QuickNotesPanel({super.key});

  @override
  State<QuickNotesPanel> createState() => _QuickNotesPanelState();
}

class _QuickNotesPanelState extends State<QuickNotesPanel> {
  final _controller = TextEditingController();

  @override
  Widget build(BuildContext context) {
    return Card(
      elevation: 0,
      color: const Color(0xFFFFF9C4), // Light yellow for notes
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(20),
        side: const BorderSide(color: Color(0xFFFBC02D), width: 0.5),
      ),
      child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text(
                  'Quick Notes 📝',
                  style: TextStyle(
                    fontSize: 16,
                    fontWeight: FontWeight.bold,
                    color: Color(0xFF5D4037),
                  ),
                ),
                Text(
                  'Auto-saved',
                  style: TextStyle(
                    fontSize: 10,
                    color: Colors.brown.withValues(alpha: 0.6),
                  ),
                ),
              ],
            ),
            const SizedBox(height: 12),
            TextField(
              controller: _controller,
              maxLines: 5,
              style: const TextStyle(
                fontSize: 14,
                height: 1.5,
                color: Color(0xFF3E2723),
              ),
              decoration: const InputDecoration(
                hintText: 'Type your ideas, doubts, or reminders here...',
                border: InputBorder.none,
                hintStyle: TextStyle(color: Colors.black38),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
