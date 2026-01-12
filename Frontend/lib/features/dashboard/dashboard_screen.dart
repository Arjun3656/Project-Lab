import 'package:flutter/material.dart';
import '../../core/constants/app_colors.dart';
import '../courses/course_list.dart';
import '../ai/ai_chat_screen.dart';
import 'widgets/welcome_card.dart';
import 'widgets/news_panel.dart';
import 'widgets/progress_panel.dart';
import 'widgets/tasks_panel.dart';
import 'widgets/courses_grid.dart';
import 'widgets/quick_notes.dart';

class DashboardScreen extends StatefulWidget {
  final Map<String, dynamic> profile;
  
  const DashboardScreen({super.key, required this.profile});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int _selectedIndex = 0;

  @override
  Widget build(BuildContext context) {
    final displayName = widget.profile['display_name'] ?? widget.profile['email'] ?? 'Student';
    
    return Scaffold(
      backgroundColor: Colors.grey.shade50,
      body: SafeArea(
        child: LayoutBuilder(
          builder: (context, constraints) {
            if (constraints.maxWidth > 900) {
              return _buildDesktopLayout(displayName);
            } else {
              return _buildMobileLayout(displayName);
            }
          },
        ),
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          // Scan & Solve Action
          Navigator.push(context, MaterialPageRoute(builder: (_) => const AIChatScreen()));
        },
        backgroundColor: AppColors.accent,
        elevation: 4,
        child: const Icon(Icons.document_scanner, color: Colors.white),
      ),
      floatingActionButtonLocation: FloatingActionButtonLocation.centerDocked,
      bottomNavigationBar: _buildBottomNavBar(),
    );
  }

  Widget _buildMobileLayout(String displayName) {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          WelcomeCard(userName: displayName),
          const SizedBox(height: 24),
          const NewsPanel(),
          const SizedBox(height: 24),
          const ProgressPanel(),
          const SizedBox(height: 24),
          const TasksPanel(),
          const SizedBox(height: 24),
          const CoursesGrid(),
          const SizedBox(height: 24),
          const QuickNotesPanel(),
          const SizedBox(height: 80), // Space for FAB
        ],
      ),
    );
  }

  Widget _buildDesktopLayout(String displayName) {
    return Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        // Main Content Area
        Expanded(
          flex: 7,
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(24),
            child: Column(
              children: [
                WelcomeCard(userName: displayName),
                const SizedBox(height: 24),
                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Expanded(child: NewsPanel()),
                    const SizedBox(width: 24),
                    Expanded(child: ProgressPanel()),
                  ],
                ),
                const SizedBox(height: 24),
                const CoursesGrid(),
              ],
            ),
          ),
        ),
        // Side Panel
        Expanded(
          flex: 3,
          child: Container(
            decoration: BoxDecoration(
              color: Colors.white,
              border: Border(left: BorderSide(color: Colors.grey.shade200)),
            ),
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(24),
              child: Column(
                children: [
                  const TasksPanel(),
                  const SizedBox(height: 24),
                  const QuickNotesPanel(),
                  const SizedBox(height: 24),
                  // Additional sidebar content can go here
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }

  Widget _buildBottomNavBar() {
    return BottomAppBar(
      shape: const CircularNotchedRectangle(),
      notchMargin: 8.0,
      child: SizedBox(
        height: 60,
        child: Row(
          mainAxisAlignment: MainAxisAlignment.spaceAround,
          children: [
            _NavBarItem(
              icon: Icons.dashboard_outlined,
              activeIcon: Icons.dashboard,
              label: 'Home',
              isSelected: _selectedIndex == 0,
              onTap: () => setState(() => _selectedIndex = 0),
            ),
            _NavBarItem(
              icon: Icons.menu_book_outlined,
              activeIcon: Icons.menu_book,
              label: 'Courses',
              isSelected: _selectedIndex == 1,
              onTap: () {
                setState(() => _selectedIndex = 1);
                Navigator.push(context, MaterialPageRoute(builder: (_) => CourseListScreen(profile: widget.profile)));
              },
            ),
            const SizedBox(width: 48), // Space for FAB
            _NavBarItem(
              icon: Icons.note_alt_outlined,
              activeIcon: Icons.note_alt,
              label: 'Notes',
              isSelected: _selectedIndex == 2,
              onTap: () => setState(() => _selectedIndex = 2),
            ),
            _NavBarItem(
              icon: Icons.person_outline,
              activeIcon: Icons.person,
              label: 'Profile',
              isSelected: _selectedIndex == 3,
              onTap: () => setState(() => _selectedIndex = 3),
            ),
          ],
        ),
      ),
    );
  }
}

class _NavBarItem extends StatelessWidget {
  final IconData icon;
  final IconData activeIcon;
  final String label;
  final bool isSelected;
  final VoidCallback onTap;

  const _NavBarItem({
    required this.icon,
    required this.activeIcon,
    required this.label,
    required this.isSelected,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return InkWell(
      onTap: onTap,
      borderRadius: BorderRadius.circular(8),
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              isSelected ? activeIcon : icon,
              color: isSelected ? AppColors.primary : Colors.grey,
              size: 24,
            ),
            const SizedBox(height: 4),
            Text(
              label,
              style: TextStyle(
                color: isSelected ? AppColors.primary : Colors.grey,
                fontSize: 12,
                fontWeight: isSelected ? FontWeight.bold : FontWeight.normal,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
