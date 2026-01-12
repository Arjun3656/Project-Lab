import 'dart:convert';
import 'package:http/http.dart' as http;
import 'auth_storage.dart';

class Api {
  static const String baseUrl = String.fromEnvironment('API_BASE', defaultValue: 'http://127.0.0.1:8001');
  static String? token;

  static Map<String, String> _headers() => {
        'Content-Type': 'application/json',
        if (token != null) 'Authorization': 'Bearer $token',
      };

  static Future<Map<String, dynamic>> signup(String email, String password, String role) async {
    final res = await http.post(Uri.parse('$baseUrl/auth/signup'), headers: _headers(), body: jsonEncode({
      'email': email,
      'password': password,
      'display_name': email.split('@')[0],
      'role': role,
    }));
    final body = jsonDecode(res.body) as Map<String, dynamic>;
    if (body['access_token'] != null) {
      token = body['access_token'] as String;
      await AuthStorage.saveToken(token!);
    }
    return body;
  }

  static Future<Map<String, dynamic>> login(String email, String password) async {
    final res = await http.post(Uri.parse('$baseUrl/auth/login'), headers: _headers(), body: jsonEncode({
      'email': email,
      'password': password,
      'display_name': '',
      'role': 'student',
    }));
    final body = jsonDecode(res.body);
    if (body['access_token'] != null) {
      token = body['access_token'] as String;
      await AuthStorage.saveToken(token!);
    }
    return body;
  }

  static Future<void> init() async {
    token = await AuthStorage.readToken();
  }

  static Future<void> logout() async {
    token = null;
    await AuthStorage.deleteToken();
  }

  static Future<List<dynamic>> getCourses() async {
    final res = await http.get(Uri.parse('$baseUrl/courses'), headers: _headers());
    return jsonDecode(res.body) as List<dynamic>;
  }

  static Future<Map<String, dynamic>> createCourse(String title, String description, bool isPublic) async {
    final res = await http.post(Uri.parse('$baseUrl/courses'), headers: _headers(), body: jsonEncode({
      'title': title,
      'description': description,
      'public': isPublic,
    }));
    return jsonDecode(res.body);
  }

  static Future<Map<String, dynamic>> me() async {
    final res = await http.get(Uri.parse('$baseUrl/auth/me'), headers: _headers());
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  static Future<List<dynamic>> getResources() async {
    final res = await http.get(Uri.parse('$baseUrl/resources/'), headers: _headers());
    return jsonDecode(res.body) as List<dynamic>;
  }

  static Future<Map<String, dynamic>> createResource(String title, String description, String type, String visibility) async {
    final res = await http.post(Uri.parse('$baseUrl/resources/'), headers: _headers(), body: jsonEncode({
      'title': title,
      'description': description,
      'resource_type': type,
      'visibility': visibility,
    }));
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  static bool mockMode = false;
  static Future<Map<String, dynamic>> askAI(String prompt) async {
    if (mockMode) {
      await Future.delayed(const Duration(milliseconds: 50));
      return {'answer': 'Mock AI response for: $prompt'};
    }
    try {
      final res = await http.post(Uri.parse('$baseUrl/ai/ask'), headers: _headers(), body: jsonEncode({'prompt': prompt}));
      final body = jsonDecode(res.body) as Map<String, dynamic>;
      // backend returns {'answer': <str>} or {'result': {...}}
      if (body.containsKey('answer')) return {'answer': body['answer']};
      if (body.containsKey('result')) return {'answer': (body['result'] is Map && body['result']['answer'] != null) ? body['result']['answer'] : body['result'].toString()};
      return body;
    } catch (e) {
      // graceful fallback
      return {'answer': 'Error: $e'};
    }
  }

  // Chat rooms
  static Future<List<dynamic>> getRooms([String? courseId]) async {
    final url = courseId != null ? '$baseUrl/chat?course_id=$courseId' : '$baseUrl/chat';
    final res = await http.get(Uri.parse(url), headers: _headers());
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as List<dynamic>;
  }

  static Future<Map<String, dynamic>> createRoom(String title, {String? courseId}) async {
    final body = {'title': title};
    if (courseId != null) body['course_id'] = courseId;
    final res = await http.post(Uri.parse('$baseUrl/chat'), headers: _headers(), body: jsonEncode(body));
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  static Future<List<dynamic>> getMessages(String roomId) async {
    final res = await http.get(Uri.parse('$baseUrl/chat/$roomId/messages'), headers: _headers());
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as List<dynamic>;
  }

  static Future<Map<String, dynamic>> postMessage(String roomId, String content) async {
    final res = await http.post(Uri.parse('$baseUrl/chat/$roomId/messages'), headers: _headers(), body: jsonEncode({'content': content}));
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  // Meetings
  static Future<Map<String, dynamic>> createMeeting(String courseId, String title, {String? scheduledAt}) async {
    final body = {'course_id': courseId, 'title': title};
    if (scheduledAt != null) body['scheduled_at'] = scheduledAt;
    final res = await http.post(Uri.parse('$baseUrl/meetings'), headers: _headers(), body: jsonEncode(body));
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  static Future<List<dynamic>> listMeetings([String? courseId]) async {
    final url = courseId != null ? '$baseUrl/meetings?course_id=$courseId' : '$baseUrl/meetings';
    final res = await http.get(Uri.parse(url), headers: _headers());
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as List<dynamic>;
  }

  static Future<Map<String, dynamic>> getMeeting(String meetingId) async {
    final res = await http.get(Uri.parse('$baseUrl/meetings/$meetingId'), headers: _headers());
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as Map<String, dynamic>;
  }

  // Admin
  static Future<Map<String, dynamic>> getAiUsage({String? userId, int days = 1}) async {
    if (mockMode) {
      await Future.delayed(const Duration(milliseconds: 50));
      return {'range': {'start': '2026-01-01', 'end': '2026-01-02'}, 'totals': {userId ?? 'u1': 12}};
    }
    final q = userId != null ? '?user_id=$userId&days=$days' : '?days=$days';
    final res = await http.get(Uri.parse('$baseUrl/admin/ai/usage$q'), headers: _headers());
    if (res.statusCode >= 400) throw Exception('Error ${res.statusCode}: ${res.body}');
    return jsonDecode(res.body) as Map<String, dynamic>;
  }
}


