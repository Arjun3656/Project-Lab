import 'package:flutter/material.dart';
import 'features/auth/signin.dart';
import 'features/auth/login_screen.dart';
import 'features/auth/signup_screen.dart';
import 'features/ai/ai_screen.dart';
import 'features/admin/ai_quota.dart';
import 'features/dashboard/dashboard_screen.dart';
import 'features/courses/course_list.dart';
import 'features/resources/resource_list.dart';
import 'features/chat/room_list.dart';
import 'features/meetings/meeting_screen.dart';

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'AI Education App - Sample',
      theme: ThemeData(primarySwatch: Colors.indigo),
      initialRoute: '/',
      routes: {
        '/': (ctx) => const SignInScreen(),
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
        '/resources': (ctx) => const ResourceListScreen(),
        '/chat': (ctx) => const RoomListScreen(),
        '/meetings': (ctx) => const MeetingScreen(),
      },
    );
  }
}
