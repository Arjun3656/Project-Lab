import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../courses/course_list.dart';
import '../resources/resource_list.dart';
import '../ai/ai_chat_screen.dart';
import '../chat/room_list.dart';
import '../meetings/meeting_screen.dart';
import '../auth/signin.dart';

class DashboardScreen extends StatelessWidget {
  final Map<String, dynamic> profile;
  const DashboardScreen({super.key, required this.profile});

  @override
  Widget build(BuildContext context) {
    final role = profile['role'] ?? 'student';
    return Scaffold(
      appBar: AppBar(
        title: Text('Dashboard - ${profile['display_name'] ?? profile['email']}'),
        actions: [
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: () async {
              await Api.logout();
              Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SignInScreen()));
            },
          )
        ],
      ),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text('Role: $role', style: const TextStyle(fontSize: 16)),
            const SizedBox(height: 16),
            Expanded(
              child: GridView.count(
                crossAxisCount: 2,
                crossAxisSpacing: 12,
                mainAxisSpacing: 12,
                children: [
                  _Tile(title: 'Courses', icon: Icons.book, onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => CourseListScreen(profile: profile)))),
                  _Tile(title: 'Resources', icon: Icons.folder, onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const ResourceListScreen()))),
                  _Tile(title: 'AI Assistant', icon: Icons.smart_toy, onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const AIChatScreen()))),
                  _Tile(title: 'Chat', icon: Icons.chat, onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const RoomListScreen()))),
                  _Tile(title: 'Meetings', icon: Icons.video_call, onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const MeetingScreen()))),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _Tile extends StatelessWidget {
  final String title;
  final IconData icon;
  final VoidCallback onTap;
  const _Tile({required this.title, required this.icon, required this.onTap});

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onTap,
      child: Card(
        elevation: 2,
        child: Center(
          child: Column(mainAxisSize: MainAxisSize.min, children: [Icon(icon, size: 40), const SizedBox(height: 8), Text(title)]),
        ),
      ),
    );
  }
}
