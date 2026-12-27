# Student Performance Analytics System

A beginner-friendly Python project that analyzes student performance using Python's built-in data structures and standard library.

This project demonstrates how to organize student records, group students by department, analyze marks, calculate averages, and maintain recent activity.

## Features

- **Student Records:** Store student information using `namedtuple`.
- **Department Grouping:** Group students by department using `defaultdict`.
- **Marks Analysis:** Calculate marks frequency using `Counter`.
- **Performance Analysis:** Find the topper, lowest scorer, class average, and department-wise averages.
- **Recent Activity:** Track recent student activity using `deque`.
- **Access History:** Maintain recently accessed students using `OrderedDict`.
- **Reusable Function:** Organize the analytics operations inside a reusable function.

## Technologies Used

- Python 3
- collections module
- namedtuple
- defaultdict
- Counter
- deque
- OrderedDict
- Lambda functions
- List comprehensions

## Project Structure

```text
student-performance-analytics/
│
├── student_analytics.py
├── README.md
└── .gitignore
```

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/student-performance-analytics.git
```

**2. Navigate to the project folder**

```bash
cd student-performance-analytics
```

**3. Run the Python program**

```bash
python student_analytics.py
```

On some systems, use:

```bash
python3 student_analytics.py
```

## Sample Dataset

The project currently uses eight sample student records.

| Name | Department | Marks |
|---|---|---:|
| Sravan | CSE | 92 |
| Rahul | CSE | 85 |
| Priya | ECE | 95 |
| Arjun | CSE | 72 |
| Sneha | ECE | 88 |
| Kiran | IT | 76 |
| Shiva | IT | 92 |
| Ram | CSE | 65 |

## Key Concepts Demonstrated

| Concept | Python Tool |
|---|---|
| Structured records | namedtuple |
| Data grouping | defaultdict |
| Frequency counting | Counter |
| Queue operations | deque |
| Ordered access tracking | OrderedDict |
| Filtering | List comprehension |
| Searching by condition | max(), min() |
| Reusable logic | Functions |

## Learning Objectives

- Understand Python's collections module.
- Practice working with structured data.
- Improve problem-solving and logical thinking.
- Apply Python data structures to a practical problem.
- Build a foundation for Data Structures and Algorithms (DSA).

## Future Improvements

- Accept student records from user input.
- Import and export student data using CSV.
- Add student search and sorting functionality.
- Generate performance reports.
- Add visualizations for marks and department averages.
- Build a simple web-based dashboard.

## Author

**Sravan Kumar**

Computer Science and Engineering Student

---

*This project was created as part of my Python and Data Structures and Algorithms learning journey.*
