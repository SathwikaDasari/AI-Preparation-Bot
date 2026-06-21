import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

NEW_DATA = {
    "python.json": [
        {
            "topic": "OOP",
            "concept": "Polymorphism",
            "explanation": "Polymorphism allows the same method to behave differently depending on the object that uses it.",
            "beginner_explanation": "It means many forms: the same action has different outcomes in different situations.",
            "example": "A remote control can operate a TV or a speaker, but the same button press adapts to the device.",
            "interview_tip": "Explain how method overriding and dynamic dispatch help in writing flexible code.",
            "related_topics": ["Inheritance", "Abstraction"],
        },
        {
            "topic": "Exception Handling",
            "concept": "Python Exception Handling",
            "explanation": "Python uses try, except, finally, and raise to manage errors without crashing programs.",
            "beginner_explanation": "It catches a mistake and gives the program a chance to respond gracefully.",
            "example": "When reading a file, you can catch missing file errors and show a user-friendly message.",
            "interview_tip": "Mention why handling exceptions improves reliability in placement-quality applications.",
            "related_topics": ["File I/O", "Debugging"],
        },
        {
            "topic": "Basics",
            "concept": "List Comprehension",
            "explanation": "A list comprehension creates a new list by applying an expression to items from an iterable in a compact way.",
            "beginner_explanation": "It is a short way to build a list from another list or range.",
            "example": "Use [x*2 for x in numbers] to make a doubled list from numbers.",
            "interview_tip": "Use list comprehensions to show clean and idiomatic Python code.",
            "related_topics": ["Iterators", "Generators"],
        },
    ],
    "java.json": [
        {
            "topic": "OOP",
            "concept": "Polymorphism",
            "explanation": "Polymorphism allows the same method name to work with different object types and produce different behaviors.",
            "beginner_explanation": "It means one name, many forms: the same action can adapt depending on the object.",
            "example": "A shape.draw() call makes a circle draw itself differently than a square.",
            "interview_tip": "Talk about method overriding, interfaces, and runtime behavior in Java.",
            "related_topics": ["Inheritance", "Interfaces"],
        },
        {
            "topic": "Exception Handling",
            "concept": "Java Exception Handling",
            "explanation": "Java separates normal code flow from error handling using try, catch, finally, throw, and throws.",
            "beginner_explanation": "It helps your program handle problems without crashing suddenly.",
            "example": "Use try/catch around file reading so the app can notify the user if the file is missing.",
            "interview_tip": "Share why checked exceptions matter and when to use custom exceptions.",
            "related_topics": ["Try/Catch", "Custom Exceptions"],
        },
        {
            "topic": "Collections",
            "concept": "ArrayList vs LinkedList",
            "explanation": "ArrayList is backed by an array and is faster for random access, while LinkedList is better for frequent insertions and deletions.",
            "beginner_explanation": "ArrayList is like an array; LinkedList is like a chain of nodes.",
            "example": "Use ArrayList when you need quick access by index, and LinkedList when you modify the list often.",
            "interview_tip": "Explain trade-offs in performance and when to choose each collection.",
            "related_topics": ["Collections Framework", "Data Structures"],
        },
    ],
    "sql.json": [
        {
            "topic": "Joins",
            "concept": "SQL JOINs",
            "explanation": "JOINs combine rows from multiple tables using related columns, allowing you to analyze connected data.",
            "beginner_explanation": "It is like matching pieces from two tables using a shared key.",
            "example": "Use JOIN to combine customer details with their orders in one query.",
            "interview_tip": "Mention INNER JOIN for matched rows and OUTER JOIN for optional relationships.",
            "related_topics": ["Normalization", "Keys"],
        },
        {
            "topic": "Keys",
            "concept": "Primary and Foreign Keys",
            "explanation": "Primary keys uniquely identify rows and foreign keys link rows across tables to maintain relationships.",
            "beginner_explanation": "A primary key is a unique ID; a foreign key points to that ID in another table.",
            "example": "An order table uses a customer_id foreign key to refer to a customer record.",
            "interview_tip": "Explain how keys enforce data integrity in relational databases.",
            "related_topics": ["Joins", "Normalization"],
        },
        {
            "topic": "Normalization",
            "concept": "Database Normalization",
            "explanation": "Normalization organizes tables to reduce redundancy and ensure consistent data using rules like 1NF, 2NF, and 3NF.",
            "beginner_explanation": "It means arranging your data so each fact is stored in one place.",
            "example": "Split customer and order data into separate tables rather than repeating customer details for every order.",
            "interview_tip": "Talk about why normalized schemas are easier to maintain and query.",
            "related_topics": ["Keys", "Database Design"],
        },
    ],
    "aws.json": [
        {
            "topic": "IAM",
            "concept": "AWS IAM",
            "explanation": "IAM manages identities and access for AWS users, groups, and roles.",
            "beginner_explanation": "It lets you control who can do what in your AWS account.",
            "example": "Create roles for developers and administrators with specific access permissions.",
            "interview_tip": "Mention least-privilege access and role-based permissions.",
            "related_topics": ["Security", "Access Management"],
        },
        {
            "topic": "S3",
            "concept": "Amazon S3",
            "explanation": "S3 is object storage for files, backups, and static assets with high durability.",
            "beginner_explanation": "Think of it as a cloud folder for storing files safely.",
            "example": "Store images and documents in S3 buckets for a web application.",
            "interview_tip": "Explain use cases like hosting assets, backups, and data lakes.",
            "related_topics": ["Storage", "Cloud Services"],
        },
        {
            "topic": "VPC",
            "concept": "AWS VPC",
            "explanation": "A VPC isolates AWS resources in a virtual network, with subnets and routing controls.",
            "beginner_explanation": "It is your own private cloud network inside AWS.",
            "example": "Create private subnets for databases and public subnets for web servers.",
            "interview_tip": "Describe why VPC design is important for security and scalability.",
            "related_topics": ["Networking", "Security"],
        },
    ],
    "dsa.json": [
        {
            "topic": "Arrays",
            "concept": "Linear Search",
            "explanation": "Linear search checks each element in an array until it finds the target.",
            "beginner_explanation": "It is like looking through a list one item at a time.",
            "example": "Scan a list of names until you find the one you need.",
            "interview_tip": "Explain when linear search is appropriate and its O(n) cost.",
            "related_topics": ["Binary Search", "Complexity"],
        },
        {
            "topic": "Strings",
            "concept": "Two-Pointer String Reversal",
            "explanation": "Reverse a string by swapping characters from both ends towards the middle.",
            "beginner_explanation": "Move two markers inward while swapping letters to flip the string.",
            "example": "Reverse 'code' to become 'edoc' by swapping the first and last letters.",
            "interview_tip": "Mention space-efficient in-place reversal when discussing strings.",
            "related_topics": ["Pointers", "Array Manipulation"],
        },
        {
            "topic": "Stacks",
            "concept": "Stack vs Queue",
            "explanation": "A stack is LIFO and a queue is FIFO; they differ in how elements are added and removed.",
            "beginner_explanation": "Stack is like a stack of plates; queue is like waiting in line.",
            "example": "Undo actions use a stack; processing printer jobs uses a queue.",
            "interview_tip": "Use real-world analogies to explain the difference clearly.",
            "related_topics": ["Data Structures", "Algorithms"],
        },
    ],
    "dbms.json": [
        {
            "topic": "ACID Properties",
            "concept": "ACID in Databases",
            "explanation": "ACID stands for Atomicity, Consistency, Isolation, and Durability, which ensure reliable transactions.",
            "beginner_explanation": "It means transactions are safe, consistent, and recoverable.",
            "example": "A bank transfer either completes fully or doesn't happen at all.",
            "interview_tip": "Talk about how ACID protects data integrity in real systems.",
            "related_topics": ["Transactions", "Database Design"],
        },
        {
            "topic": "Indexing",
            "concept": "Database Indexing",
            "explanation": "Indexes speed up query performance by creating quick lookup paths for table columns.",
            "beginner_explanation": "It is like an index in a book for faster searching.",
            "example": "An index on customer_id helps queries find customer orders quickly.",
            "interview_tip": "Mention trade-offs between faster reads and slower writes.",
            "related_topics": ["Query Optimization", "Schema Design"],
        },
        {
            "topic": "Transactions",
            "concept": "Database Transactions",
            "explanation": "A transaction is a group of operations that succeed or fail together to keep the database consistent.",
            "beginner_explanation": "It is like a single ticket that either fully goes through or is canceled.",
            "example": "Saving an order and reducing stock should both happen together or not at all.",
            "interview_tip": "Explain commit, rollback, and isolation levels clearly.",
            "related_topics": ["ACID", "Concurrency"],
        },
    ],
}


if __name__ == '__main__':
    for filename, payload in NEW_DATA.items():
        path = DATA_DIR / filename
        path.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print('Wrote', ', '.join(NEW_DATA.keys()))
