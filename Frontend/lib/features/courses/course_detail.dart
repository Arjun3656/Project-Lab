import 'package:flutter/material.dart';

class CourseDetailScreen extends StatelessWidget {
  final Map<String, dynamic> course;
  const CourseDetailScreen({super.key, required this.course});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(course['title'] ?? 'Course')),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(course['title'] ?? '', style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold)),
          const SizedBox(height: 8),
          Text(course['description'] ?? ''),
          const SizedBox(height: 16),
          ElevatedButton(onPressed: () {
            // Open chat or meeting in real app
            showDialog(context: context, builder: (_) => AlertDialog(title: const Text('Chat / Meeting'), content: const Text('This would open chat or meeting window'), actions: [TextButton(onPressed: () => Navigator.pop(context), child: const Text('Close'))]));
          }, child: const Text('Open Course Chat / Meeting'))
        ]),
      ),
    );
  }
}
