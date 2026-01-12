import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ai_education_app/features/admin/ai_quota.dart';
import 'package:ai_education_app/core/api.dart';

void main() {
  testWidgets('AI quota screen displays mock totals', (WidgetTester tester) async {
    Api.mockMode = true;
    await tester.pumpWidget(const MaterialApp(home: AIQuotaScreen()));
    await tester.pumpAndSettle();

    expect(find.textContaining('Totals:'), findsOneWidget);
    expect(find.textContaining('u1:'), findsOneWidget);
  });
}
