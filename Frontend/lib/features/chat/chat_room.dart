import 'package:flutter/material.dart';
import '../../core/api.dart';

class ChatRoomScreen extends StatefulWidget {
  final String roomId;
  const ChatRoomScreen({super.key, required this.roomId});

  @override
  _ChatRoomScreenState createState() => _ChatRoomScreenState();
}

class _ChatRoomScreenState extends State<ChatRoomScreen> {
  final _messages = <Map<String,dynamic>>[];
  final _controller = TextEditingController();
  bool _loading = false;

  @override
  void initState() {
    super.initState();
    _fetch();
  }

  Future<void> _fetch() async {
    setState(() => _loading = true);
    try {
      final res = await Api.getMessages(widget.roomId);
      setState(() => _messages.clear());
      setState(() => _messages.addAll(res));
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  Future<void> _send() async {
    if (_controller.text.trim().isEmpty) return;
    final content = _controller.text.trim();
    _controller.clear();
    try {
      await Api.postMessage(widget.roomId, content);
      await _fetch();
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Send error: $e')));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Course Chat')),
      body: Column(children: [
        if (_loading) const LinearProgressIndicator(),
        Expanded(child: ListView.builder(itemCount: _messages.length, itemBuilder: (ctx, i) {
          final m = _messages[i];
          return ListTile(title: Text(m['content'] ?? ''), subtitle: Text(m['created_at'] ?? ''));
        })),
        Padding(padding: const EdgeInsets.all(8.0), child: Row(children: [
          Expanded(child: TextField(controller: _controller, decoration: const InputDecoration(hintText: 'Message...'))),
          IconButton(icon: const Icon(Icons.send), onPressed: _send)
        ]))
      ]),
    );
  }
}
