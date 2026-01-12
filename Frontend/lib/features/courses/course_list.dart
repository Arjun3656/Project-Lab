import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../../widgets/app_scaffold.dart';
import 'course_detail.dart';

class CourseListScreen extends StatefulWidget {
  final Map<String, dynamic> profile;
  const CourseListScreen({super.key, required this.profile});

  @override
  _CourseListScreenState createState() => _CourseListScreenState();
}

class _CourseListScreenState extends State<CourseListScreen> {
  List<dynamic> _courses = [];
  bool _loading = false;

  final _title = TextEditingController();
  final _description = TextEditingController();

  @override
  void initState() {
    super.initState();
    _fetch();
  }

  Future<void> _fetch() async {
    setState(() => _loading = true);
    try {
      final c = await Api.getCourses();
      setState(() => _courses = c);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  Future<void> _create() async {
    if (widget.profile['role'] != 'teacher') {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Only teachers can create courses')));
      return;
    }
    try {
      await Api.createCourse(_title.text, _description.text, true);
      _title.clear();
      _description.clear();
      await _fetch();
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Create error: $e')));
    }
  }

  @override
  Widget build(BuildContext context) {
    return AppScaffold(
      title: 'Courses - ${widget.profile['role']}',
      profile: widget.profile,
      currentIndex: 1,
      body: _loading ? const Center(child: CircularProgressIndicator()) : Column(
        children: [
          if (widget.profile['role'] == 'teacher') Padding(
            padding: const EdgeInsets.all(8.0),
            child: Column(children: [
              TextField(controller: _title, decoration: const InputDecoration(labelText: 'Course Title')),
              TextField(controller: _description, decoration: const InputDecoration(labelText: 'Description')),
              ElevatedButton(onPressed: _create, child: const Text('Create Course')),
            ]),
          ),
          Expanded(child: ListView.builder(itemCount: _courses.length, itemBuilder: (ctx, i) {
            final c = _courses[i];
            return ListTile(
              title: Text(c['title'] ?? ''),
              subtitle: Text(c['description'] ?? ''),
              onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => CourseDetailScreen(course: c))),
            );
          }))
        ],
      ),
    );
  }
}
