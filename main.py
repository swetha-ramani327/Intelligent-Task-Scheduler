import sqlite3
import time
from datetime import datetime

# Connect to database
conn = sqlite3.connect("tasks.db")

# Create cursor
cursor = conn.cursor()

# Create tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT NOT NULL,
    task_date TEXT,
    task_time TEXT,
    priority TEXT,
    status TEXT DEFAULT 'Pending',
    retry_count INTEGER DEFAULT 0
)
""")

# Save changes
conn.commit()

# Close database
conn.close()

print("Database created successfully!")
# Insert a new task only if it does not already exist
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
SELECT id FROM tasks
WHERE task_name = ? AND task_date = ? AND task_time = ?
""", ("Python Practice", "2026-12-06", "10:00 AM"))

existing_task = cursor.fetchone()

if existing_task is None:
    cursor.execute("""
    INSERT INTO tasks (task_name, task_date, task_time, priority)
    VALUES (?, ?, ?, ?)
    """, ("Python Practice", "2026-12-06", "10:00 AM", "High"))

    conn.commit()
    print("Task inserted successfully!")
else:
    print("Task already exists!")

conn.close()
# Retrieve tasks
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM tasks")

tasks = cursor.fetchall()

for task in tasks:
    print(task)

conn.close()
# Update task
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE tasks
SET status = ?
WHERE id = ?
""", ("Completed", 1))

conn.commit()
conn.close()

print("Task updated successfully!")
# Update task priority
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE tasks
SET priority = ?
WHERE id = ?
""", ("Low", 1))

conn.commit()
conn.close()

print("Task priority updated successfully!")
# Delete task
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
DELETE FROM tasks
WHERE id = ?
""", (1,))

conn.commit()
conn.close()

print("Task deleted successfully!")
# Get current date and time
now = datetime.now()

print("Current Date:", now.date())
print("Current Time:", now.time())
# Compare scheduled date and time

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
SELECT task_date, task_time
FROM tasks
WHERE id = ?
""", (2,))

task = cursor.fetchone()

if task:
    scheduled_time = datetime.strptime(
        task[0] + " " + task[1],
        "%Y-%m-%d %I:%M %p"
    )

    now = datetime.now()

    if now >= scheduled_time:
        print("Task is ready to execute!")
    else:
        print("Task is scheduled for future.")

conn.close()
# Function to execute a task


def execute_task(task_name):
    print("Executing task:", task_name)

    if task_name == "Python Practice":
        print("Reminder: Start your Python Practice!")

    return False    
# Function to retry failed tasks

def retry_task(task_id, task_name):

    max_retries = 3

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT retry_count FROM tasks WHERE id = ?",
        (task_id,)
    )

    result = cursor.fetchone()

    if result is None:
        print("Task not found!")
        conn.close()
        return

    retry_count = result[0]

    while retry_count < max_retries:

        try:
            print("Retry attempt:", retry_count + 1)

            success = execute_task(task_name)

            if success:
                cursor.execute("""
                UPDATE tasks
                SET status = 'Completed'
                WHERE id = ?
                """, (task_id,))

                conn.commit()
                print("Task completed successfully!")
                conn.close()
                return

            raise Exception("Task execution failed")

        except Exception as e:

            retry_count += 1

            cursor.execute("""
            UPDATE tasks
            SET retry_count = ?
            WHERE id = ?
            """, (retry_count, task_id))

            conn.commit()

            print("Task failed:", e)

    print("Maximum retries reached!")
    conn.close()


# Check pending tasks
conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
SELECT id, task_name, task_date, task_time
FROM tasks
WHERE id = ? AND status = 'Pending'
""", (2,))

tasks = cursor.fetchall()

for task in tasks:

    scheduled_time = datetime.strptime(
        task[2] + " " + task[3],
        "%Y-%m-%d %I:%M %p"
    )

    now = datetime.now()

   

 if now >= scheduled_time:
    retry_task(task[0], task[1])

else:
    print("Task is not due yet.")

conn.close()
    
        print("Task is not due yet.")

conn.close()

# Background task scheduler
print("Task scheduler started...")

while True:

    conn = sqlite3.connect("tasks.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, task_name, task_date, task_time
    FROM tasks
    WHERE id = ? AND status = 'Pending'
    """, (2,))

    task = cursor.fetchone()

    if task:
        scheduled_time = datetime.strptime(
            task[2] + " " + task[3],
            "%Y-%m-%d %I:%M %p"
        )

        now = datetime.now()

        if now >= scheduled_time:

           retry_task(task[0], task[1])

    conn.close()

    time.sleep(5)