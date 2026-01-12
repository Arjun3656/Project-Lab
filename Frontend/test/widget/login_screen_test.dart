import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ai_education_app/features/auth/login_screen.dart';
import 'package:ai_education_app/features/courses/course_list.dart';
import 'package:ai_education_app/core/services/auth_service.dart';

void main() {
  testWidgets('Login screen -> successful sign in navigates to courses', (WidgetTester tester) async {
    // Enable mock mode to avoid network calls
    AuthService.mockMode = true;
    AuthService.mockProfile = {'id': 'u1', 'email': 'a@b.test', 'role': 'student', 'display_name': 'Tester'};

    await tester.pumpWidget(MaterialApp(home: const LoginScreen()));

    // find inputs
    expect(find.byType(TextField), findsNWidgets(2));
    await tester.enterText(find.widgetWithText(TextField, 'Email'), 'a@b.test');
    await tester.enterText(find.widgetWithText(TextField, 'Password'), 'pass');

    // Tap sign in (use button finder to avoid ambiguity)
    await tester.tap(find.widgetWithText(ElevatedButton, 'Sign In'));
    await tester.pumpAndSettle();

    // After sign in, CourseListScreen should be shown
    expect(find.byType(CourseListScreen), findsOneWidget);
    expect(find.textContaining('Courses -'), findsOneWidget);
  });
}
