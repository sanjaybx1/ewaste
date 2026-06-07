# ============================================================
#          E-WASTE MANAGEMENT SYSTEM
#          Developed using Python and MySQL
#          Subject: Computer Science
#          Class: XII
# ============================================================

# ------------------------------------------------------------
# SECTION 1: IMPORTING REQUIRED MODULES
# ------------------------------------------------------------
import mysql.connector
import datetime

# ------------------------------------------------------------
# SECTION 2: DATABASE CONNECTION
# ------------------------------------------------------------

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        port=3306
    )
    print("Connected Successfully")

except mysql.connector.Error as err:
    print("+ Error is:")
    print(err)

cursor = db.cursor()

# ------------------------------------------------------------
# SECTION 3: DATABASE AND TABLE SETUP
# ------------------------------------------------------------

cursor.execute("USE ewaste")

cursor.execute("""
CREATE TABLE IF NOT EXISTS ewaste(
    id        INT AUTO_INCREMENT PRIMARY KEY,
    name      VARCHAR(100),
    item      VARCHAR(100),
    quantity  INT,
    phone     VARCHAR(15),
    address   VARCHAR(200),
    date_added DATE
)
""")

# Second table: Category Master
cursor.execute("""
CREATE TABLE IF NOT EXISTS ewaste_categories(
    cat_id    INT AUTO_INCREMENT PRIMARY KEY,
    category  VARCHAR(100),
    description VARCHAR(200)
)
""")

# Third table: Disposal Log
cursor.execute("""
CREATE TABLE IF NOT EXISTS disposal_log(
    log_id     INT AUTO_INCREMENT PRIMARY KEY,
    ewaste_id  INT,
    disposed_by VARCHAR(100),
    remarks    VARCHAR(200),
    dispose_date DATE
)
""")

print("")
print("====================================================")
print("        E-WASTE MANAGEMENT SYSTEM                  ")
print("====================================================")
print("  Helping the environment, one device at a time!   ")
print("====================================================")


# ------------------------------------------------------------
# SECTION 4: HELPER FUNCTIONS
# ------------------------------------------------------------

def print_separator():
    print("\n" + "-" * 50)

def get_today():
    return datetime.date.today()

def display_record(row):
    print("\n  ID       :", row[0])
    print("  Name     :", row[1])
    print("  Item     :", row[2])
    print("  Quantity :", row[3])
    print("  Phone    :", row[4])
    print("  Address  :", row[5])
    if len(row) > 6:
        print("  Date     :", row[6])
    print("  " + "-" * 45)

def validate_phone(phone):
    if len(phone) == 10 and phone.isdigit():
        return True
    return False

def validate_quantity(q):
    if q > 0:
        return True
    return False


# ------------------------------------------------------------
# SECTION 5: CATEGORY MANAGEMENT FUNCTIONS
# ------------------------------------------------------------

def add_category():
    print_separator()
    print("----- ADD CATEGORY -----")
    category = input("Enter Category Name (e.g. Mobile, Laptop): ")
    desc     = input("Enter Description: ")
    sql = "INSERT INTO ewaste_categories(category, description) VALUES(%s, %s)"
    cursor.execute(sql, (category, desc))
    db.commit()
    print("\n  Category Added Successfully!")

def view_categories():
    print_separator()
    print("----- ALL CATEGORIES -----")
    cursor.execute("SELECT * FROM ewaste_categories")
    rows = cursor.fetchall()
    if not rows:
        print("  No categories found.")
    else:
        for row in rows:
            print(f"\n  Cat ID      : {row[0]}")
            print(f"  Category    : {row[1]}")
            print(f"  Description : {row[2]}")
            print("  " + "-" * 40)


# ------------------------------------------------------------
# SECTION 6: DISPOSAL LOG FUNCTIONS
# ------------------------------------------------------------

def log_disposal():
    print_separator()
    print("----- LOG DISPOSAL -----")
    eid         = int(input("Enter E-Waste Record ID to Dispose: "))
    disposed_by = input("Enter Name of Disposal Officer: ")
    remarks     = input("Enter Remarks: ")
    sql = """
        INSERT INTO disposal_log(ewaste_id, disposed_by, remarks, dispose_date)
        VALUES(%s, %s, %s, %s)
    """
    cursor.execute(sql, (eid, disposed_by, remarks, get_today()))
    db.commit()
    print("\n  Disposal Logged Successfully!")

def view_disposal_log():
    print_separator()
    print("----- DISPOSAL LOG -----")
    cursor.execute("SELECT * FROM disposal_log")
    rows = cursor.fetchall()
    if not rows:
        print("  No disposal records found.")
    else:
        for row in rows:
            print(f"\n  Log ID       : {row[0]}")
            print(f"  E-Waste ID   : {row[1]}")
            print(f"  Disposed By  : {row[2]}")
            print(f"  Remarks      : {row[3]}")
            print(f"  Dispose Date : {row[4]}")
            print("  " + "-" * 40)


# ------------------------------------------------------------
# SECTION 7: REPORT GENERATION FUNCTION
# ------------------------------------------------------------

def generate_summary_report():
    print_separator()
    print("====== SUMMARY REPORT ======")
    print(f"  Report Date : {get_today()}")
    print()

    cursor.execute("SELECT COUNT(*) FROM ewaste")
    total = cursor.fetchone()[0]
    print(f"  Total E-Waste Records  : {total}")

    cursor.execute("SELECT SUM(quantity) FROM ewaste")
    qty = cursor.fetchone()[0]
    print(f"  Total Items Collected  : {qty if qty else 0}")

    cursor.execute("SELECT COUNT(*) FROM disposal_log")
    disposed = cursor.fetchone()[0]
    print(f"  Total Disposed Entries : {disposed}")

    cursor.execute("SELECT COUNT(*) FROM ewaste_categories")
    cats = cursor.fetchone()[0]
    print(f"  Total Categories       : {cats}")

    print()
    print("  Top 3 Most Common Items:")
    cursor.execute("""
        SELECT item, SUM(quantity) as total
        FROM ewaste
        GROUP BY item
        ORDER BY total DESC
        LIMIT 3
    """)
    top_items = cursor.fetchall()
    if top_items:
        for idx, row in enumerate(top_items, 1):
            print(f"    {idx}. {row[0]}  -> Qty: {row[1]}")
    else:
        print("    No data available.")
    print("=" * 30)


# ------------------------------------------------------------
# SECTION 8: SEARCH BY ITEM FUNCTION
# ------------------------------------------------------------

def search_by_item():
    print_separator()
    print("----- SEARCH BY ITEM -----")
    item_name = input("Enter Item Name to Search: ")
    sql = "SELECT * FROM ewaste WHERE item LIKE %s"
    cursor.execute(sql, ('%' + item_name + '%',))
    result = cursor.fetchall()
    if result:
        print(f"\n  {len(result)} record(s) found:\n")
        for row in result:
            display_record(row)
    else:
        print("\n  No records found for this item.")


# ------------------------------------------------------------
# SECTION 9: VIEW RECORDS IN DATE RANGE
# ------------------------------------------------------------

def view_by_date_range():
    print_separator()
    print("----- SEARCH BY DATE RANGE -----")
    start = input("Enter Start Date (YYYY-MM-DD): ")
    end   = input("Enter End Date   (YYYY-MM-DD): ")
    sql   = "SELECT * FROM ewaste WHERE date_added BETWEEN %s AND %s"
    cursor.execute(sql, (start, end))
    result = cursor.fetchall()
    if result:
        print(f"\n  {len(result)} record(s) found:\n")
        for row in result:
            display_record(row)
    else:
        print("\n  No records found in this date range.")


# ------------------------------------------------------------
# SECTION 10: MAIN MENU - CORE CRUD OPERATIONS
# ------------------------------------------------------------

while True:
    print("""
====================================================
              MAIN MENU
====================================================
  1.  Add New E-Waste Record
  2.  View All Records
  3.  Search Record by Name
  4.  Update Record
  5.  Delete Record
  6.  Search by Item Type
  7.  Add E-Waste Category
  8.  View All Categories
  9.  Log Disposal
  10. View Disposal Log
  11. View Records by Date Range
  12. Generate Summary Report
  13. Exit
====================================================
""")

    choice = input("Enter Your Choice: ")

    # ----------------------------------------------------------
    # OPTION 1: ADD RECORD
    # ----------------------------------------------------------
    if choice == '1':
        print_separator()
        print("----- ADD E-WASTE RECORD -----")
        name     = input("Enter User Name    : ")
        item     = input("Enter E-Waste Item : ")

        try:
            quantity = int(input("Enter Quantity     : "))
            if not validate_quantity(quantity):
                print("  Quantity must be greater than 0!")
                continue
        except ValueError:
            print("  Invalid quantity entered!")
            continue

        phone = input("Enter Phone Number : ")
        if not validate_phone(phone):
            print("  Warning: Phone number should be 10 digits!")

        address = input("Enter Address      : ")

        sql = """
            INSERT INTO ewaste(name, item, quantity, phone, address, date_added)
            VALUES(%s, %s, %s, %s, %s, %s)
        """
        values = (name, item, quantity, phone, address, get_today())
        cursor.execute(sql, values)
        db.commit()
        print("\n  Record Added Successfully!")
        print(f"  New Record ID: {cursor.lastrowid}")

    # ----------------------------------------------------------
    # OPTION 2: VIEW ALL RECORDS
    # ----------------------------------------------------------
    elif choice == '2':
        print_separator()
        print("----- ALL E-WASTE RECORDS -----")
        cursor.execute("SELECT * FROM ewaste")
        records = cursor.fetchall()
        if len(records) == 0:
            print("  No Records Found.")
        else:
            print(f"\n  Total Records Found: {len(records)}\n")
            for row in records:
                display_record(row)

    # ----------------------------------------------------------
    # OPTION 3: SEARCH BY NAME
    # ----------------------------------------------------------
    elif choice == '3':
        print_separator()
        print("----- SEARCH RECORD BY NAME -----")
        search_name = input("Enter Name to Search: ")
        sql = "SELECT * FROM ewaste WHERE name LIKE %s"
        cursor.execute(sql, ('%' + search_name + '%',))
        result = cursor.fetchall()
        if result:
            print(f"\n  {len(result)} record(s) found:\n")
            for row in result:
                display_record(row)
        else:
            print("\n  No Record Found.")

    # ----------------------------------------------------------
    # OPTION 4: UPDATE RECORD
    # ----------------------------------------------------------
    elif choice == '4':
        print_separator()
        print("----- UPDATE RECORD -----")
        try:
            update_id    = int(input("Enter Record ID  : "))
            new_item     = input("Enter New Item   : ")
            new_quantity = int(input("Enter New Qty    : "))
        except ValueError:
            print("  Invalid input!")
            continue

        sql = """
            UPDATE ewaste
            SET item=%s, quantity=%s
            WHERE id=%s
        """
        cursor.execute(sql, (new_item, new_quantity, update_id))
        db.commit()
        if cursor.rowcount > 0:
            print("\n  Record Updated Successfully!")
        else:
            print("\n  No record found with that ID.")

    # ----------------------------------------------------------
    # OPTION 5: DELETE RECORD
    # ----------------------------------------------------------
    elif choice == '5':
        print_separator()
        print("----- DELETE RECORD -----")
        try:
            delete_id = int(input("Enter Record ID to Delete: "))
        except ValueError:
            print("  Invalid ID!")
            continue

        confirm = input(f"  Are you sure you want to delete ID {delete_id}? (yes/no): ")
        if confirm.lower() == 'yes':
            sql = "DELETE FROM ewaste WHERE id=%s"
            cursor.execute(sql, (delete_id,))
            db.commit()
            if cursor.rowcount > 0:
                print("\n  Record Deleted Successfully!")
            else:
                print("\n  No record found with that ID.")
        else:
            print("  Delete operation cancelled.")

    # ----------------------------------------------------------
    # OPTION 6 to 12: EXTENDED FEATURES
    # ----------------------------------------------------------
    elif choice == '6':
        search_by_item()

    elif choice == '7':
        add_category()

    elif choice == '8':
        view_categories()

    elif choice == '9':
        log_disposal()

    elif choice == '10':
        view_disposal_log()

    elif choice == '11':
        view_by_date_range()

    elif choice == '12':
        generate_summary_report()

    # ----------------------------------------------------------
    # OPTION 13: EXIT
    # ----------------------------------------------------------
    elif choice == '13':
        print("\n====================================================")
        print("  Thank You for Using E-Waste Management System!   ")
        print("  Together we protect our environment.             ")
        print("====================================================\n")
        break

    else:
        print("\n  Invalid Choice! Please enter a number from 1 to 13.")

# ------------------------------------------------------------
# SECTION 11: CLOSE DATABASE CONNECTION
# ------------------------------------------------------------
cursor.close()
db.close()
print("  Database connection closed.")
