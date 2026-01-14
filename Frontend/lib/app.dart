import 'package:flutter/material.dart';
import 'core/theme/app_theme.dart';
import 'features/auth/login_screen.dart';
import 'features/auth/signup_screen.dart';
import 'features/ai/ai_screen.dart';
import 'features/admin/ai_quota.dart';
import 'features/dashboard/dashboard_screen.dart';
import 'features/courses/course_list.dart';
import 'features/resources/resource_list.dart';
import 'features/chat/room_list.dart';
import 'features/meetings/meeting_screen.dart';
import 'features/tasks/task_page.dart';
import 'features/reminders/reminder_page.dart';
import 'features/scan/scan_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'AI Education App - Sample',
      theme: AppTheme.lightTheme,
      initialRoute: '/',
      routes: {
        '/': (ctx) => const LoginScreen(),
        '/login': (ctx) => const LoginScreen(),
        '/signup': (ctx) => const SignupScreen(),
        '/ai': (ctx) => const AIScreen(),
        '/admin/ai': (ctx) => const AIQuotaScreen(),
        '/dashboard': (ctx) {
          final profile = ModalRoute.of(ctx)?.settings.arguments as Map<String, dynamic>?;
          return DashboardScreen(profile: profile ?? {});
        },
        '/courses': (ctx) {
          final profile = ModalRoute.of(ctx)?.settings.arguments as Map<String, dynamic>?;
          return CourseListScreen(profile: profile ?? {});
        },
        '/resources': (ctx) {
          final profile = ModalRoute.of(ctx)?.settings.arguments as Map<String, dynamic>?;
          return ResourceListScreen(profile: profile);
        },
        '/chat': (ctx) {
          final profile = ModalRoute.of(ctx)?.settings.arguments as Map<String, dynamic>?;
          return RoomListScreen(profile: profile);
        },
        '/meetings': (ctx) {
          final profile = ModalRoute.of(ctx)?.settings.arguments as Map<String, dynamic>?;
          return MeetingScreen(profile: profile);
        },
        '/tasks': (ctx) => const TaskPage(),
        '/reminders': (ctx) => const ReminderPage(),
        '/scan': (ctx) => const ScanScreen(),
      },
    );
  }
}
