import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ai_education_app/features/auth/signup_screen.dart';
import 'package:ai_education_app/features/auth/role_selection.dart';
import 'package:ai_education_app/core/services/auth_service.dart';
import 'package:ai_education_app/features/courses/course_list.dart';

void main() {
  testWidgets('Signup role selection updates role and navigation after signup', (WidgetTester tester) async {
    AuthService.mockMode = true;
    AuthService.mockProfile = {'id': 'u2', 'email': 'x@y.test', 'role': 'student', 'display_name': 'SignUp'};

    await tester.pumpWidget(MaterialApp(home: const SignupScreen()));

    // Default role text present
    expect(find.text('Role: '), findsOneWidget);
    expect(find.text('student'), findsOneWidget);

    // Open role picker
    await tester.tap(find.text('Change'));
    await tester.pumpAndSettle();

    // RoleSelectionScreen should be present
    expect(find.byType(RoleSelectionScreen), findsOneWidget);

    // Choose teacher
    await tester.tap(find.text('Teacher'));
    await tester.pumpAndSettle();

    // Back on signup screen, role changed
    expect(find.text('teacher'), findsOneWidget);

    // Fill details and submit
    await tester.enterText(find.widgetWithText(TextField, 'Email'), 'x@y.test');
    await tester.enterText(find.widgetWithText(TextField, 'Password'), 'pass');
    await tester.tap(find.text('Create account'));
    await tester.pumpAndSettle();

    // Should navigate to CourseListScreen
    expect(find.byType(CourseListScreen), findsOneWidget);
    expect(find.textContaining('Courses -'), findsOneWidget);
  });
}
