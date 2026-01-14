import '../../widgets/app_scaffold.dart';
import '../../core/api.dart';
import 'package:flutter/material.dart';
import 'widgets/search_filter_bar.dart';
import 'widgets/category_selector.dart';
import 'widgets/continue_learning_card.dart';
import 'widgets/course_card.dart';
import 'course_detail.dart';

class CourseListScreen extends StatefulWidget {
  final Map<String, dynamic> profile;
  const CourseListScreen({super.key, required this.profile});

  @override
  State<CourseListScreen> createState() => _CourseListScreenState();
}

class _CourseListScreenState extends State<CourseListScreen> {
  final TextEditingController _searchController = TextEditingController();
  String _selectedCategory = 'All';
  String _sortBy = 'popular';
  bool _isLoading = true;
  bool _isLoadingPopular = true;
  List<dynamic> _courses = [];
  List<dynamic> _popularCourses = [];
  List<dynamic> _enrolledCourses = [];
  String? _error;

  final List<String> _categories = [
    'All', 'Physics', 'Chemistry', 'Mathematics', 'Computer Science', 'AI / ML', 'Govt Exams'
  ];

  @override
  void initState() {
    super.initState();
    _loadCourses();
    _loadPopularCourses();
    if (widget.profile['role'] == 'student') {
      _loadEnrolledCourses();
    }
    _searchController.addListener(_onSearchChanged);
  }

  @override
  void dispose() {
    _searchController.removeListener(_onSearchChanged);
    _searchController.dispose();
    super.dispose();
  }

  void _onSearchChanged() {
    // Debounce search - reload after user stops typing
    Future.delayed(const Duration(milliseconds: 500), () {
      if (_searchController.text.length >= 3 || _searchController.text.isEmpty) {
        _loadCourses();
      }
    });
  }

  Future<void> _loadCourses() async {
    setState(() {
      _isLoading = true;
      _error = null;
    });

    try {
      final courses = await Api.getCourses(
        category: _selectedCategory == 'All' ? null : _selectedCategory,
        sortBy: _sortBy,
        search: _searchController.text.isEmpty ? null : _searchController.text,
      );
      setState(() {
        _courses = courses;
        _isLoading = false;
      });
    } catch (e) {
      setState(() {
        _error = e.toString();
        _isLoading = false;
      });
    }
  }

  Future<void> _loadPopularCourses() async {
    setState(() {
      _isLoadingPopular = true;
    });

    try {
      final courses = await Api.getPopularCourses(limit: 5);
      setState(() {
        _popularCourses = courses;
        _isLoadingPopular = false;
      });
    } catch (e) {
      setState(() {
        _isLoadingPopular = false;
      });
    }
  }

  Future<void> _loadEnrolledCourses() async {
    try {
      final courses = await Api.getMyEnrolledCourses();
      setState(() {
        _enrolledCourses = courses;
      });
    } catch (e) {
      // Silently fail - not critical
    }
  }

  String _formatDuration(double? hours) {
    if (hours == null) return 'N/A';
    if (hours < 1) {
      return '${(hours * 60).round()}m';
    }
    final h = hours.floor();
    final m = ((hours - h) * 60).round();
    return m > 0 ? '${h}h ${m}m' : '${h}h';
  }

  Map<String, dynamic> _formatCourseForCard(dynamic course) {
    return {
      'id': course['id'],
      'title': course['title'] ?? '',
      'instructor': course['teacher_name'] ?? 'Unknown',
      'rating': course['rating']?.toStringAsFixed(1) ?? '0.0',
      'duration': _formatDuration(course['duration_hours']),
      'level': course['level'] ?? 'Beginner',
      'students': course['enrollment_count'] ?? 0,
      'image': course['image_url'] ?? 'https://images.unsplash.com/photo-1509228468518-180dd4864904?q=80&w=2940&auto=format&fit=crop',
      'status': course['enrollment_count'] != null && course['enrollment_count'] > 1000 ? 'Popular' : null,
      'category': course['category'] ?? 'General',
      'description': course['description'] ?? '',
      'price': course['price'] ?? 0.0,
      'enrolled': course['enrolled'] ?? false,
      'progress': course['progress'] ?? 0.0,
    };
  }

  @override
  Widget build(BuildContext context) {
    final filteredCourses = _selectedCategory == 'All'
        ? _courses
        : _courses.where((c) => c['category'] == _selectedCategory).toList();

    return AppScaffold(
      title: 'Courses',
      profile: widget.profile,
      currentIndex: 1,
      body: _error != null && _courses.isEmpty
          ? Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Icon(Icons.error_outline, size: 64, color: Colors.red),
                  const SizedBox(height: 16),
                  Text('Error: $_error'),
                  const SizedBox(height: 16),
                  ElevatedButton(
                    onPressed: _loadCourses,
                    child: const Text('Retry'),
                  ),
                ],
              ),
            )
          : CustomScrollView(
              physics: const BouncingScrollPhysics(),
              slivers: [
                SliverToBoxAdapter(
                  child: Padding(
                    padding: const EdgeInsets.only(top: 16, bottom: 24),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        SearchFilterBar(
                          controller: _searchController,
                          onFilterTap: () {
                            showModalBottomSheet(
                              context: context,
                              builder: (context) => Container(
                                padding: const EdgeInsets.all(16),
                                child: Column(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    const Text('Sort By', style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),
                                    const SizedBox(height: 16),
                                    _SortOptionTile(
                                      title: 'Popular',
                                      selected: _sortBy == 'popular',
                                      onTap: () {
                                        setState(() => _sortBy = 'popular');
                                        _loadCourses();
                                        Navigator.pop(context);
                                      },
                                    ),
                                    _SortOptionTile(
                                      title: 'Rating',
                                      selected: _sortBy == 'rating',
                                      onTap: () {
                                        setState(() => _sortBy = 'rating');
                                        _loadCourses();
                                        Navigator.pop(context);
                                      },
                                    ),
                                    _SortOptionTile(
                                      title: 'Newest',
                                      selected: _sortBy == 'newest',
                                      onTap: () {
                                        setState(() => _sortBy = 'newest');
                                        _loadCourses();
                                        Navigator.pop(context);
                                      },
                                    ),
                                    _SortOptionTile(
                                      title: 'Price',
                                      selected: _sortBy == 'price',
                                      onTap: () {
                                        setState(() => _sortBy = 'price');
                                        _loadCourses();
                                        Navigator.pop(context);
                                      },
                                    ),
                                  ],
                                ),
                              ),
                            );
                          },
                        ),
                        const SizedBox(height: 24),
                        CategorySelector(
                          categories: _categories,
                          onSelected: (category) {
                            setState(() => _selectedCategory = category);
                            _loadCourses();
                          },
                        ),
                        const SizedBox(height: 32),
                        // Popular Courses Section
                        if (_selectedCategory == 'All') ...[
                          Padding(
                            padding: const EdgeInsets.symmetric(horizontal: 16),
                            child: Row(
                              mainAxisAlignment: MainAxisAlignment.spaceBetween,
                              children: [
                                const Text(
                                  'Popular Courses',
                                  style: TextStyle(
                                    fontSize: 18,
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                TextButton(
                                  onPressed: () {
                                    setState(() => _sortBy = 'popular');
                                    _loadCourses();
                                  },
                                  child: const Text('See All'),
                                ),
                              ],
                            ),
                          ),
                          _isLoadingPopular
                              ? const SizedBox(
                                  height: 180,
                                  child: Center(child: CircularProgressIndicator()),
                                )
                              : _popularCourses.isEmpty
                                  ? const SizedBox(height: 180)
                                  : SizedBox(
                                      height: 180,
                                      child: ListView.separated(
                                        scrollDirection: Axis.horizontal,
                                        padding: const EdgeInsets.symmetric(horizontal: 16),
                                        itemCount: _popularCourses.length,
                                        separatorBuilder: (_, __) => const SizedBox(width: 16),
                                        itemBuilder: (context, index) {
                                          final course = _popularCourses[index];
                                          return GestureDetector(
                                            onTap: () {
                                              Navigator.push(
                                                context,
                                                MaterialPageRoute(
                                                  builder: (_) => CourseDetailScreen(course: course),
                                                ),
                                              );
                                            },
                                            child: CourseCard(
                                              title: course['title'] ?? '',
                                              instructor: course['teacher_name'] ?? 'Unknown',
                                              rating: course['rating']?.toStringAsFixed(1) ?? '0.0',
                                              duration: _formatDuration(course['duration_hours']),
                                              level: course['level'] ?? 'Beginner',
                                              students: course['enrollment_count'] ?? 0,
                                              imageUrl: course['image_url'] ?? 'https://images.unsplash.com/photo-1509228468518-180dd4864904?q=80&w=2940&auto=format&fit=crop',
                                              status: 'Popular',
                                            ),
                                          );
                                        },
                                      ),
                                    ),
                        ],
                        // Continue Learning Section (for enrolled students)
                        if (_selectedCategory == 'All' && widget.profile['role'] == 'student' && _enrolledCourses.isNotEmpty) ...[
                          const SizedBox(height: 32),
                          Padding(
                            padding: const EdgeInsets.symmetric(horizontal: 16),
                            child: Row(
                              mainAxisAlignment: MainAxisAlignment.spaceBetween,
                              children: [
                                const Text(
                                  'Continue Learning',
                                  style: TextStyle(
                                    fontSize: 18,
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                TextButton(
                                  onPressed: () {},
                                  child: const Text('See All'),
                                ),
                              ],
                            ),
                          ),
                          SizedBox(
                            height: 180,
                            child: ListView.separated(
                              scrollDirection: Axis.horizontal,
                              padding: const EdgeInsets.symmetric(horizontal: 16),
                              itemCount: _enrolledCourses.length > 3 ? 3 : _enrolledCourses.length,
                              separatorBuilder: (_, __) => const SizedBox(width: 16),
                              itemBuilder: (context, index) {
                                final course = _enrolledCourses[index];
                                return ContinueLearningCard(
                                  title: course['title'] ?? '',
                                  lastLesson: 'Progress: ${(course['progress'] ?? 0.0).toStringAsFixed(0)}%',
                                  progress: (course['progress'] ?? 0.0) / 100.0,
                                  imageUrl: course['image_url'] ?? 'https://images.unsplash.com/photo-1509228468518-180dd4864904?q=80&w=2940&auto=format&fit=crop',
                                );
                              },
                            ),
                          ),
                        ],
                        const SizedBox(height: 32),
                        Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 16),
                          child: Row(
                            mainAxisAlignment: MainAxisAlignment.spaceBetween,
                            children: [
                              Text(
                                _selectedCategory == 'All' ? 'All Courses' : '$_selectedCategory Courses',
                                style: const TextStyle(
                                  fontSize: 18,
                                  fontWeight: FontWeight.bold,
                                ),
                              ),
                              if (_sortBy != 'popular')
                                TextButton(
                                  onPressed: () {
                                    setState(() => _sortBy = 'popular');
                                    _loadCourses();
                                  },
                                  child: const Text('Sort by Popular'),
                                ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
                _isLoading
                    ? const SliverFillRemaining(
                        child: Center(child: CircularProgressIndicator()),
                      )
                    : filteredCourses.isEmpty
                        ? SliverFillRemaining(
                            child: Center(
                              child: Column(
                                mainAxisAlignment: MainAxisAlignment.center,
                                children: [
                                  const Icon(Icons.search_off, size: 64, color: Colors.grey),
                                  const SizedBox(height: 16),
                                  const Text('No courses found'),
                                  const SizedBox(height: 16),
                                  ElevatedButton(
                                    onPressed: _loadCourses,
                                    child: const Text('Refresh'),
                                  ),
                                ],
                              ),
                            ),
                          )
                        : SliverPadding(
                            padding: const EdgeInsets.symmetric(horizontal: 16),
                            sliver: SliverGrid(
                              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                                crossAxisCount: 2,
                                mainAxisSpacing: 16,
                                crossAxisSpacing: 16,
                                childAspectRatio: 0.8,
                              ),
                              delegate: SliverChildBuilderDelegate(
                                (context, index) {
                                  final course = filteredCourses[index];
                                  final formattedCourse = _formatCourseForCard(course);
                                  return GestureDetector(
                                    onTap: () {
                                      Navigator.push(
                                        context,
                                        MaterialPageRoute(
                                          builder: (_) => CourseDetailScreen(course: course),
                                        ),
                                      );
                                    },
                                    child: CourseCard(
                                      title: formattedCourse['title'],
                                      instructor: formattedCourse['instructor'],
                                      rating: formattedCourse['rating'],
                                      duration: formattedCourse['duration'],
                                      level: formattedCourse['level'],
                                      students: formattedCourse['students'],
                                      imageUrl: formattedCourse['image'],
                                      status: formattedCourse['status'],
                                    ),
                                  );
                                },
                                childCount: filteredCourses.length,
                              ),
                            ),
                          ),
              ],
            ),
    );
  }
}

class _SortOptionTile extends StatelessWidget {
  final String title;
  final bool selected;
  final VoidCallback onTap;
  const _SortOptionTile({required this.title, required this.selected, required this.onTap});

  @override
  Widget build(BuildContext context) {
    return ListTile(
      title: Text(title),
      trailing: selected ? const Icon(Icons.check, color: Colors.green) : null,
      onTap: onTap,
    );
  }
}
