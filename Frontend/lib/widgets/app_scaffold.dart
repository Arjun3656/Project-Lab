import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../features/ai/ai_chat_screen.dart';
import '../features/auth/signin.dart';

class AppScaffold extends StatelessWidget {
  final String title;
  final Widget body;
  final List<Widget>? actions;
  final Widget? floatingActionButton;
  final FloatingActionButtonLocation? floatingActionButtonLocation;
  final bool showNavigationBar;
  final int currentIndex;
  final Map<String, dynamic>? profile;

  const AppScaffold({
    super.key,
    required this.title,
    required this.body,
    this.actions,
    this.floatingActionButton,
    this.floatingActionButtonLocation,
    this.showNavigationBar = true,
    this.currentIndex = 0,
    this.profile,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        leading: Builder(
          builder: (context) => IconButton(
            icon: const Icon(Icons.more_horiz), // 3 dots icon
            tooltip: 'Menu',
            onPressed: () {
              showModalBottomSheet(
                context: context,
                builder: (ctx) => _buildTopMenu(context),
              );
            },
          ),
        ),
        title: Text(title),
        actions: actions ?? [
          IconButton(
            icon: const Icon(Icons.logout),
            onPressed: () async {
              await Api.logout();
              Navigator.pushReplacement(
                context,
                MaterialPageRoute(builder: (_) => const SignInScreen()),
              );
            },
          ),
        ],
      ),
      body: body,
      bottomNavigationBar: showNavigationBar ? _buildBottomNavigationBar(context) : null,
      floatingActionButton: _buildFloatingAIButton(context),
      floatingActionButtonLocation: FloatingActionButtonLocation.endFloat,
    );
  }

  Widget _buildTopMenu(BuildContext context) {
    return SafeArea(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          ListTile(
            leading: const Icon(Icons.dashboard),
            title: const Text('Dashboard'),
            onTap: () {
              Navigator.pop(context);
              _handleNavigation(context, 0);
            },
          ),
          ListTile(
            leading: const Icon(Icons.book),
            title: const Text('Courses'),
            onTap: () {
              Navigator.pop(context);
              _handleNavigation(context, 1);
            },
          ),
          ListTile(
            leading: const Icon(Icons.folder),
            title: const Text('Resources'),
            onTap: () {
              Navigator.pop(context);
              _handleNavigation(context, 2);
            },
          ),
          ListTile(
            leading: const Icon(Icons.chat),
            title: const Text('Chat'),
            onTap: () {
              Navigator.pop(context);
              _handleNavigation(context, 3);
            },
          ),
          ListTile(
            leading: const Icon(Icons.video_call),
            title: const Text('Meetings'),
            onTap: () {
              Navigator.pop(context);
              _handleNavigation(context, 4);
            },
          ),
          ListTile(
            leading: const Icon(Icons.check_circle_outline),
            title: const Text('Tasks'),
            onTap: () {
              Navigator.pop(context);
              Navigator.pushNamed(context, '/tasks');
            },
          ),
          ListTile(
            leading: const Icon(Icons.alarm),
            title: const Text('Reminders'),
            onTap: () {
              Navigator.pop(context);
              Navigator.pushNamed(context, '/reminders');
            },
          ),
        ],
      ),
    );
  }

  Widget _buildBottomNavigationBar(BuildContext context) {
    return NavigationBar(
      selectedIndex: currentIndex,
      onDestinationSelected: (index) {
        _handleNavigation(context, index);
      },
      destinations: const [
        NavigationDestination(
          icon: Icon(Icons.dashboard),
          label: 'Dashboard',
        ),
        NavigationDestination(
          icon: Icon(Icons.book),
          label: 'Courses',
        ),
        NavigationDestination(
          icon: Icon(Icons.folder),
          label: 'Resources',
        ),
        NavigationDestination(
          icon: Icon(Icons.chat),
          label: 'Chat',
        ),
        NavigationDestination(
          icon: Icon(Icons.video_call),
          label: 'Meetings',
        ),
      ],
    );
  }

  Widget _buildFloatingAIButton(BuildContext context) {
    // Combined column: Scan button above AI Assistant
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        FloatingActionButton(
          heroTag: 'scan_fab',
          onPressed: () {
            Navigator.pushNamed(context, '/scan');
          },
          backgroundColor: Colors.blueGrey,
          child: const Icon(Icons.camera_alt, color: Colors.white),
          tooltip: 'Scan to solve',
        ),
        const SizedBox(height: 12),
        FloatingActionButton(
          heroTag: 'ai_fab',
          onPressed: () {
            Navigator.push(
              context,
              MaterialPageRoute(builder: (_) => const AIChatScreen()),
            );
          },
          backgroundColor: Theme.of(context).primaryColor,
          child: const Icon(Icons.smart_toy, color: Colors.white),
          tooltip: 'AI Assistant',
        ),
      ],
    );
  }

  void _handleNavigation(BuildContext context, int index) async {
    if (index == currentIndex) return;

    // Get profile from current route or fetch from API
    Map<String, dynamic>? navProfile = profile;
    if (navProfile == null) {
      try {
        navProfile = await Api.me();
      } catch (e) {
        // If can't get profile, navigate without it
      }
    }

    switch (index) {
      case 0:
        Navigator.pushReplacementNamed(context, '/dashboard', arguments: navProfile);
        break;
      case 1:
        Navigator.pushReplacementNamed(context, '/courses', arguments: navProfile);
        break;
      case 2:
        Navigator.pushReplacementNamed(context, '/resources', arguments: navProfile);
        break;
      case 3:
        Navigator.pushReplacementNamed(context, '/chat', arguments: navProfile);
        break;
      case 4:
        Navigator.pushReplacementNamed(context, '/meetings', arguments: navProfile);
        break;
    }
  }
}