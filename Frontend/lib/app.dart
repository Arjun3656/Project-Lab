import 'package:flutter/material.dart';
import 'features/auth/signin.dart';
import 'features/auth/login_screen.dart';
import 'features/auth/signup_screen.dart';
import 'features/ai/ai_screen.dart';
import 'features/admin/ai_quota.dart';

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
      },
    );
  }
}
