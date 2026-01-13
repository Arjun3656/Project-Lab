import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../../widgets/app_scaffold.dart';

class MeetingScreen extends StatefulWidget {
  final Map<String, dynamic>? profile;
  MeetingScreen({super.key, this.profile});

  @override
  _MeetingScreenState createState() => _MeetingScreenState();
}

class _MeetingScreenState extends State<MeetingScreen> {
  List<dynamic> _meetings = [];
  bool _loading = false;
  final _title = TextEditingController();
  final _courseId = TextEditingController();

  @override
  void initState() {
    super.initState();
    _fetch();
  }

  Future<void> _fetch() async {
    setState(() => _loading = true);
    try {
      final res = await Api.listMeetings();
      setState(() => _meetings = res);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  Future<void> _create() async {
    try {
      await Api.createMeeting(_courseId.text, _title.text);
      _title.clear();
      _courseId.clear();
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
      title: 'Meetings',
      currentIndex: 4,
      profile: profile,
      body: Column(children: [
        Padding(padding: const EdgeInsets.all(8.0), child: Column(children: [
          TextField(controller: _courseId, decoration: const InputDecoration(labelText: 'Course ID (optional)')),
          TextField(controller: _title, decoration: const InputDecoration(labelText: 'Meeting Title')),
          const SizedBox(height: 8),
          ElevatedButton(onPressed: _create, child: const Text('Create Meeting'))
        ])),
        if (_loading) const LinearProgressIndicator(),
        Expanded(child: ListView.builder(itemCount: _meetings.length, itemBuilder: (ctx, i) {
          final m = _meetings[i];
          final joinUrl = m['join_url'] ?? m['room'] ?? m['jitsi_room'] != null ? 'https://meet.jit.si/${m['jitsi_room']}' : '';
          return ListTile(
            title: Text(m['title'] ?? ''),
            subtitle: Text(m['scheduled_at'] ?? ''),
            trailing: TextButton(onPressed: () {
              showDialog(context: context, builder: (_) => AlertDialog(title: const Text('Join Meeting'), content: Text('Open this URL: $joinUrl'), actions: [TextButton(onPressed: () => Navigator.pop(context), child: const Text('Close'))]));
            }, child: const Text('Join')),
          );
        })),
      ]),
    );
  }
}
