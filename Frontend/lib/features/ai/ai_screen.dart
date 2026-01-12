import 'package:flutter/material.dart';
import '../../core/api.dart';

class AIScreen extends StatefulWidget {
  const AIScreen({super.key});

  @override
  State<AIScreen> createState() => _AIScreenState();
}

class _AIScreenState extends State<AIScreen> {
  final _controller = TextEditingController();
  String _result = '';
  bool _loading = false;

  Future<void> _ask() async {
    final prompt = _controller.text.trim();
    if (prompt.isEmpty) return;
    setState(() => _loading = true);
    final res = await Api.askAI(prompt);
    setState(() {
      _loading = false;
      _result = res['answer']?.toString() ?? res.toString();
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('AI Assistant')),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(children: [
          TextField(controller: _controller, decoration: const InputDecoration(labelText: 'Ask a question or summarize:')),
          const SizedBox(height: 12),
          ElevatedButton(onPressed: _loading ? null : _ask, child: _loading ? const CircularProgressIndicator() : const Text('Ask')),
          const SizedBox(height: 12),
          Expanded(child: SingleChildScrollView(child: Text(_result)))
        ]),
      ),
    );
  }
}
