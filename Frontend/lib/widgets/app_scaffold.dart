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
    return FloatingActionButton(
      onPressed: () {
        Navigator.push(
          context,
          MaterialPageRoute(builder: (_) => const AIChatScreen()),
        );
      },
      backgroundColor: Theme.of(context).primaryColor,
      child: const Icon(Icons.smart_toy, color: Colors.white),
      tooltip: 'AI Assistant',
    );
  }

  void _handleNavigation(BuildContext context, int index) {
    if (index == currentIndex) return;

    switch (index) {
      case 0:
        Navigator.pushReplacementNamed(context, '/dashboard', arguments: profile);
        break;
      case 1:
        Navigator.pushReplacementNamed(context, '/courses', arguments: profile);
        break;
      case 2:
        Navigator.pushReplacementNamed(context, '/resources');
        break;
      case 3:
        Navigator.pushReplacementNamed(context, '/chat');
        break;
      case 4:
        Navigator.pushReplacementNamed(context, '/meetings');
        break;
    }
  }
}