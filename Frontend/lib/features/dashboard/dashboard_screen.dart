import 'package:flutter/material.dart';
import '../../widgets/app_scaffold.dart';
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

  @override
  Widget build(BuildContext context) {
    final displayName = widget.profile['display_name'] ?? widget.profile['email'] ?? 'Student';
    return AppScaffold(
      title: 'Dashboard',
      profile: widget.profile,
      currentIndex: 0,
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
      // The floating AI button is already provided by AppScaffold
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
}
