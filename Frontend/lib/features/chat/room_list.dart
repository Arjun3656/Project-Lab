import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../../widgets/app_scaffold.dart';
import 'chat_room.dart';

class RoomListScreen extends StatefulWidget {
  final Map<String, dynamic>? profile;
  RoomListScreen({super.key, this.profile});

  @override
  _RoomListScreenState createState() => _RoomListScreenState();
}

class _RoomListScreenState extends State<RoomListScreen> {
  List<dynamic> _rooms = [];
  bool _loading = false;
  final _title = TextEditingController();

  @override
  void initState() {
    super.initState();
    _fetch();
  }

  Future<void> _fetch() async {
    setState(() => _loading = true);
    try {
      final res = await Api.getRooms();
      setState(() => _rooms = res);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  Future<void> _create() async {
    try {
      await Api.createRoom(_title.text);
      _title.clear();
      await _fetch();
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Create error: $e')));
    }
  }

  @override
  Widget build(BuildContext context) {
    // Use profile from widget or route arguments
    final profile = widget.profile ?? (ModalRoute.of(context)?.settings.arguments as Map<String, dynamic>?);
    
    return AppScaffold(
      title: 'Chat Rooms',
      currentIndex: 3,
      profile: profile,
      body: Column(children: [
        Padding(padding: const EdgeInsets.all(8.0), child: Row(children: [
          Expanded(child: TextField(controller: _title, decoration: const InputDecoration(labelText: 'Room Title'))),
          ElevatedButton(onPressed: _create, child: const Text('Create'))
        ])),
        _loading ? const LinearProgressIndicator() : Expanded(child: ListView.builder(itemCount: _rooms.length, itemBuilder: (ctx, i) {
          final r = _rooms[i];
          return ListTile(title: Text(r['title'] ?? ''), onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => ChatRoomScreen(roomId: r['id']))));
        }))
      ]),
    );
  }
}
