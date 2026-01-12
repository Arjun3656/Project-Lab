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
  final _scroll = ScrollController();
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
      setState(() => _messages.addAll(List<Map<String,dynamic>>.from(res)));
      // scroll to bottom
      await Future.delayed(const Duration(milliseconds: 100));
      if (_scroll.hasClients) _scroll.jumpTo(_scroll.position.maxScrollExtent);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  bool _sending = false;

  Future<void> _send() async {
    if (_controller.text.trim().isEmpty) return;
    final content = _controller.text.trim();
    _controller.clear();
    setState(() => _sending = true);
    try {
      await Api.postMessage(widget.roomId, content);
      await _fetch();
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Send error: $e')));
    } finally {
      setState(() => _sending = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Course Chat')),
      body: Column(children: [
        if (_loading) const LinearProgressIndicator(),
        Expanded(child: ListView.builder(controller: _scroll, itemCount: _messages.length, itemBuilder: (ctx, i) {
          final m = _messages[i];
          final sender = m['sender_id'] ?? 'Unknown';
          final ts = m['created_at'] ?? '';
          return ListTile(
            title: Text(m['content'] ?? ''),
            subtitle: Text('$sender • $ts'),
          );
        })),

        Padding(padding: const EdgeInsets.all(8.0), child: Row(children: [
          Expanded(child: TextField(controller: _controller, decoration: const InputDecoration(hintText: 'Message...'))),
          IconButton(icon: _sending ? const SizedBox(width:24,height:24,child:CircularProgressIndicator(strokeWidth:2)) : const Icon(Icons.send), onPressed: _sending ? null : _send)
        ]))
      ]),
    );
  }
}
