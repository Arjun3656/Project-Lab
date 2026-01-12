import 'package:flutter/material.dart';
import '../../core/constants/app_colors.dart';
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

  // Mock Data
  final List<String> _categories = [
    'All', 'Physics', 'Chemistry', 'Mathematics', 'Computer Science', 'AI / ML', 'Govt Exams'
  ];

  final List<Map<String, dynamic>> _continueLearning = [
    {
      'title': 'Advanced Physics: Quantum Mechanics',
      'lastLesson': 'Lesson 4: Wave-Particle Duality',
      'progress': 0.65,
      'image': 'https://images.unsplash.com/photo-1636466497217-26a8cbeaf0aa?q=80&w=2874&auto=format&fit=crop',
    },
    {
      'title': 'Calculus II: Integration',
      'lastLesson': 'Lesson 2: Integration by Parts',
      'progress': 0.3,
      'image': 'https://images.unsplash.com/photo-1635070041078-e363dbe005cb?q=80&w=2960&auto=format&fit=crop',
    },
  ];

  final List<Map<String, dynamic>> _courses = [
    {
      'title': 'Machine Learning A-Z: Hands-On Python',
      'instructor': 'Dr. Angela Yu',
      'rating': '4.8',
      'duration': '42h 30m',
      'level': 'Beginner',
      'students': 15400,
      'image': 'https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?q=80&w=2940&auto=format&fit=crop',
      'status': 'Bestseller',
      'category': 'AI / ML',
      'description': 'Master Machine Learning on Python & R. Have a great intuition of many Machine Learning models.',
    },
    {
      'title': 'Complete JEE Main Physics Bootcamp',
      'instructor': 'H.C. Verma',
      'rating': '4.9',
      'duration': '60h 15m',
      'level': 'Advanced',
      'students': 8900,
      'image': 'https://images.unsplash.com/photo-1632571401005-458e9d244591?q=80&w=2942&auto=format&fit=crop',
      'status': 'Popular',
      'category': 'Physics',
      'description': 'Comprehensive physics course for JEE Main aspirants covering all key concepts.',
    },
    {
      'title': 'Organic Chemistry Masterclass',
      'instructor': 'Prof. Dave',
      'rating': '4.7',
      'duration': '28h 45m',
      'level': 'Intermediate',
      'students': 5600,
      'image': 'https://images.unsplash.com/photo-1532094349884-543bc11b234d?q=80&w=2940&auto=format&fit=crop',
      'status': null,
      'category': 'Chemistry',
      'description': 'Master Organic Chemistry with this in-depth course. Perfect for college students.',
    },
    {
      'title': 'Flutter & Dart: The Complete Guide',
      'instructor': 'Maximilian',
      'rating': '4.8',
      'duration': '35h 10m',
      'level': 'Beginner',
      'students': 12300,
      'image': 'https://images.unsplash.com/photo-1617042375876-a72e3c892672?q=80&w=2946&auto=format&fit=crop',
      'status': 'New',
      'category': 'Computer Science',
    },
    {
      'title': 'Mathematics for Machine Learning',
      'instructor': 'Imperial College London',
      'rating': '4.6',
      'duration': '18h 20m',
      'level': 'Intermediate',
      'students': 3400,
      'image': 'https://images.unsplash.com/photo-1509228468518-180dd4864904?q=80&w=2940&auto=format&fit=crop',
      'status': null,
      'category': 'Mathematics',
    },
    {
      'title': 'NDA Exam Preparation Strategy',
      'instructor': 'Major General S.K.',
      'rating': '4.9',
      'duration': '12h 00m',
      'level': 'Beginner',
      'students': 21000,
      'image': 'https://images.unsplash.com/photo-1579373903781-fd5c0c30c4cd?q=80&w=2874&auto=format&fit=crop',
      'status': 'Govt Exam',
      'category': 'Govt Exams',
      'description': 'Strategic preparation guide for NDA exam aspirants by retired Major General.',
    },
  ];

  @override
  Widget build(BuildContext context) {
    final filteredCourses = _selectedCategory == 'All'
        ? _courses
        : _courses.where((c) => c['category'] == _selectedCategory).toList();

    return Scaffold(
      backgroundColor: Colors.grey.shade50,
      appBar: AppBar(
        title: const Text('Courses', style: TextStyle(color: AppColors.textPrimary, fontWeight: FontWeight.bold)),
        backgroundColor: Colors.white,
        elevation: 0,
        centerTitle: false,
        iconTheme: const IconThemeData(color: AppColors.textPrimary),
        actions: [
          IconButton(
            icon: const Icon(Icons.notifications_outlined),
            onPressed: () {},
          ),
          Padding(
            padding: const EdgeInsets.only(right: 16),
            child: CircleAvatar(
              backgroundColor: AppColors.primary,
              radius: 18,
              child: Text(
                (widget.profile['display_name'] ?? 'U')[0].toUpperCase(),
                style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
              ),
            ),
          ),
        ],
      ),
      body: CustomScrollView(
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
                      // Show filter modal
                    },
                  ),
                  const SizedBox(height: 24),
                  CategorySelector(
                    categories: _categories,
                    onSelected: (category) {
                      setState(() => _selectedCategory = category);
                    },
                  ),
                  const SizedBox(height: 32),
                  
                  // Continue Learning Section
                  if (_selectedCategory == 'All') ...[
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
                              color: AppColors.textPrimary,
                            ),
                          ),
                          TextButton(
                            onPressed: () {},
                            child: const Text('See All', style: TextStyle(color: AppColors.primary)),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 16),
                    SizedBox(
                      height: 120,
                      child: ListView.builder(
                        scrollDirection: Axis.horizontal,
                        padding: const EdgeInsets.symmetric(horizontal: 16),
                        itemCount: _continueLearning.length,
                        itemBuilder: (context, index) {
                          final item = _continueLearning[index];
                          return ContinueLearningCard(
                            title: item['title'],
                            lastLesson: item['lastLesson'],
                            progress: item['progress'],
                            imageUrl: item['image'],
                          );
                        },
                      ),
                    ),
                    const SizedBox(height: 32),
                    
                    // Recommended Section
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 16),
                      child: Row(
                        children: [
                          const Text(
                            'Recommended for You',
                            style: TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.bold,
                              color: AppColors.textPrimary,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                            decoration: BoxDecoration(
                              gradient: AppColors.primaryGradient,
                              borderRadius: BorderRadius.circular(12),
                            ),
                            child: const Text(
                              'AI Pick',
                              style: TextStyle(color: Colors.white, fontSize: 10, fontWeight: FontWeight.bold),
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 16),
                  ],
                ],
              ),
            ),
          ),
          
          // Courses Grid
          SliverPadding(
            padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
            sliver: SliverGrid(
              gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
                maxCrossAxisExtent: 300,
                childAspectRatio: 0.75,
                crossAxisSpacing: 16,
                mainAxisSpacing: 24,
              ),
              delegate: SliverChildBuilderDelegate(
                (context, index) {
                  final course = filteredCourses[index];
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
                      title: course['title'],
                      instructor: course['instructor'],
                      rating: course['rating'],
                      duration: course['duration'],
                      level: course['level'],
                      students: course['students'],
                      imageUrl: course['image'],
                      status: course['status'],
                    ),
                  );
                },
                childCount: filteredCourses.length,
              ),
            ),
          ),
          const SliverToBoxAdapter(child: SizedBox(height: 40)),
        ],
      ),
      floatingActionButton: widget.profile['role'] == 'teacher'
          ? FloatingActionButton.extended(
              onPressed: () {
                // Navigate to create course
              },
              backgroundColor: AppColors.primary,
              icon: const Icon(Icons.add, color: Colors.white),
              label: const Text('Create Course', style: TextStyle(color: Colors.white)),
            )
          : FloatingActionButton(
              onPressed: () {
                // Ask AI about courses
              },
              backgroundColor: AppColors.accent,
              child: const Icon(Icons.auto_awesome, color: Colors.white),
            ),
    );
  }
}
