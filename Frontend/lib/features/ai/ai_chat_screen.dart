import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../../widgets/app_scaffold.dart';

class AIChatScreen extends StatefulWidget {
  const AIChatScreen({super.key});

  @override
  _AIChatScreenState createState() => _AIChatScreenState();
}

class _AIChatScreenState extends State<AIChatScreen> {
  final _controller = TextEditingController();
  final List<Map<String, String>> _messages = [];
  bool _loading = false;

  Future<void> _send() async {
    if (_controller.text.trim().isEmpty) return;
    final prompt = _controller.text.trim();
    setState(() {
      _messages.add({'user': prompt});
      _controller.clear();
      _loading = true;
    });
    try {
      final res = await Api.askAI(prompt);
      setState(() {
        _messages.add({'ai': res['answer'] ?? 'No response'});
      });
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('AI error: $e')));
    }
    setState(() => _loading = false);
  }

  @override
  Widget build(BuildContext context) {
    // Get profile from route arguments or fetch it
    final profile = ModalRoute.of(context)?.settings.arguments as Map<String, dynamic>?;
    
    return AppScaffold(
      title: 'AI Assistant',
      showNavigationBar: false, // Hide navigation bar for AI chat to avoid confusion
      profile: profile,
      body: Column(children: [
        Expanded(child: ListView.builder(itemCount: _messages.length, itemBuilder: (ctx, i) {
          final m = _messages[i];
          if (m.containsKey('user')) return ListTile(title: Text(m['user']!), leading: const Icon(Icons.person));
          return ListTile(title: Text(m['ai']!), leading: const Icon(Icons.smart_toy));
        })),
        if (_loading) const LinearProgressIndicator(),
        Padding(padding: const EdgeInsets.all(8.0), child: Row(children: [
          Expanded(child: TextField(controller: _controller, decoration: const InputDecoration(hintText: 'Ask a question...'))),
          IconButton(icon: const Icon(Icons.send), onPressed: _loading ? null : _send),
        ]))
      ]),
    );
  }
}
