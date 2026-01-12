import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ai_education_app/features/ai/ai_screen.dart';
import 'package:ai_education_app/core/api.dart';

void main() {
  testWidgets('AI screen shows result from API', (WidgetTester tester) async {
    Api.mockMode = true;
    await tester.pumpWidget(const MaterialApp(home: AIScreen()));

    expect(find.byType(TextField), findsOneWidget);
    await tester.enterText(find.byType(TextField), 'Summarize this');
    await tester.tap(find.widgetWithText(ElevatedButton, 'Ask'));
    await tester.pumpAndSettle();

    expect(find.textContaining('Mock AI response'), findsOneWidget);
  });
}
