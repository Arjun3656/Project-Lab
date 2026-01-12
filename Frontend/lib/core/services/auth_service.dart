import '../api.dart';

class AuthService {
  // Test helpers
  static bool mockMode = false;
  static Map<String, dynamic> mockProfile = {'id': 'test', 'email': 'test@example.com', 'role': 'student', 'display_name': 'Test User'};

  static Future<Map<String, dynamic>> signIn(String email, String password) async {
    if (mockMode) {
      // simulate network latency
      await Future.delayed(const Duration(milliseconds: 50));
      return mockProfile;
    }
    final res = await Api.login(email, password);
    if (res['access_token'] != null) {
      Api.token = res['access_token'] as String;
      await Api.init();
      final profile = await Api.me();
      return profile;
    }
    throw Exception('Invalid credentials');
  }

  static Future<Map<String, dynamic>> signUp(String email, String password, String role, {String? displayName}) async {
    if (mockMode) {
      await Future.delayed(const Duration(milliseconds: 50));
      final p = Map<String, dynamic>.from(mockProfile);
      p['role'] = role;
      p['display_name'] = displayName ?? 'Test User';
      return p;
    }
    final res = await Api.signup(email, password, role, displayName: displayName);
    if (res['access_token'] != null) {
      Api.token = res['access_token'] as String;
      await Api.init();
      final profile = await Api.me();
      return profile;
    }
    throw Exception('Signup failed');
  }

  static Future<void> signOut() async {
    await Api.logout();
  }
}
