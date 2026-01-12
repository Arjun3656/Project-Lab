import 'package:flutter/material.dart';
import '../widgets/dashboard_button.dart';

class DashboardScreen extends StatelessWidget {
  final String role; // student or teacher

  const DashboardScreen({super.key, required this.role});

  @override
  Widget build(BuildContext context) {
    final buttons = role == 'student'
        ? studentButtons(context)
        : teacherButtons(context);

    return Scaffold(
      backgroundColor: Colors.grey[100],
      appBar: AppBar(
        title: const Text('Dashboard'),
        centerTitle: true,
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: GridView.count(
          crossAxisCount: 2,
          crossAxisSpacing: 16,
          mainAxisSpacing: 16,
          children: buttons,
        ),
      ),
    );
  }

  // ---------------- STUDENT BUTTONS ----------------

  List<Widget> studentButtons(BuildContext context) {
    return [
      DashboardButton(
        icon: Icons.menu_book,
        title: "My Courses",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.smart_toy,
        title: "AI Assistant",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.folder,
        title: "Resource Store",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.video_call,
        title: "Live Classes",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.chat,
        title: "Course Chat",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.person,
        title: "Profile",
        onTap: () {},
      ),
    ];
  }

  // ---------------- TEACHER BUTTONS ----------------

  List<Widget> teacherButtons(BuildContext context) {
    return [
      DashboardButton(
        icon: Icons.create,
        title: "Create Course",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.upload_file,
        title: "Upload Resources",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.smart_toy,
        title: "AI Assistant",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.video_call,
        title: "Schedule Class",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.group,
        title: "Manage Students",
        onTap: () {},
      ),
      DashboardButton(
        icon: Icons.person,
        title: "Profile",
        onTap: () {},
      ),
    ];
  }
}
