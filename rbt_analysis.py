import time
import random
import csv

#Node class to store a book and tree connections
class RBNode:
    def __init__(self, book_id, title, authors, color='RED'):
        self.book_id = book_id
        self.title = title
        self.authors = authors
        self.color = color
        self.left = None
        self.right = None
        self.parent = None

#Main structure of Red-Black Tree
class RedBlackTree:
    def __init__(self):
        self.NIL = RBNode(-1, "", "", 'BLACK') #special leaf nodes
        self.root = self.NIL #start with empty tree
        self.search_comparisons = 0
        
        
   #Inserion (adding books) 
    def insert(self, book_id, title, authors):
        new_node = RBNode(book_id, title, authors)
        new_node.left = self.NIL
        new_node.right = self.NIL
        new_node.parent = self.NIL
        
        y = self.NIL
        x = self.root
        
        # BST insertion
        while x != self.NIL:
            y = x
            if new_node.book_id < x.book_id:
                x = x.left
            else:
                x = x.right
        
        new_node.parent = y
        
        if y == self.NIL:
            self.root = new_node
        elif new_node.book_id < y.book_id:
            y.left = new_node
        else:
            y.right = new_node
        
        new_node.color = 'RED'
        self.insert_fixup(new_node)
    
    def insert_fixup(self, z):
        while z.parent.color == 'RED':
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self.left_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self.right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self.right_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self.left_rotate(z.parent.parent)
            if z == self.root:
                break
        self.root.color = 'BLACK'
        

    #Rotations (keep tree balanced)
    def left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.NIL:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y
    
    def right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.NIL:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

        
    #Search (finding books)
    def search(self, book_id):
        """Search for a book by ID and count comparisons"""
        self.search_comparisons = 0
        current = self.root
        
        while current != self.NIL:
            self.search_comparisons += 1
            if book_id == current.book_id:
                return current, self.search_comparisons
            elif book_id < current.book_id:
                current = current.left
            else:
                current = current.right
        
        return None, self.search_comparisons


    def _get_height(self, node):
        """Calculate tree height"""
        if node == self.NIL:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))


                
#Loading books from DataSet
def load_books_csv(filename):
    books = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                # Try different possible column names for book ID:
                book_id = row.get('book_id') or row.get('id') or row.get('bookID') or row.get('ISBN') or i
                title = row.get('title', f'Book {i}')
                authors = row.get('authors', 'Unknown Author')
                
                # Convert to integer if possible
                try:
                    book_id = int(book_id)
                except:
                    book_id = i  # Fallback to row number
                
                books.append((book_id, title, authors))
        
        print(f"✅ Successfully loaded {filename} with {len(books)} rows")
        print(f"Columns found: {reader.fieldnames}")  # This shows what columns you have
        return books
    except FileNotFoundError:
        print(f"❌ {filename} not found!")
        return []
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return []



# Main Function that runs
def interactive_search():
    books = load_books_csv('books.csv')
    
    if not books:
        print("Using sample data instead...")
        # Create sample data if CSV fails
        books = [(i, f"Book Title {i}", f"Author {i % 50}") for i in range(1000)]
    
    # Create Red-Black Tree
    tree = RedBlackTree()
    
    print(f"\nBuilding Red-Black Tree with {len(books)} books...")
    
    # Add books to the tree
    for book_id, title, authors in books:
        tree.insert(book_id, title, authors)
    
    print(f"✅ Tree built with {len(books)} books")
    print("=" * 60)


    # Get root ID for best case
    root_id = tree.root.book_id
    
    print("\n" + "=" * 50)
    print("🔍 INTERACTIVE BOOK SEARCH")
    print("=" * 50)
    print(f"Available Book IDs: 1 to 45641 (with gaps)")
    print(f"💡 SEARCH TIPS:")
    print(f"   • BEST CASE: ID {root_id} (1 comparison)")
    print(f"   • WORST CASE: Some edge IDs like 45641 (24 comparisons)")
    print(f"   • AVERAGE CASE: Most other IDs")
    print(f"   • NOT FOUND: Try 50000")
    print(f"\n📊 Cases Explained:")
    print(f"   BEST CASE: O(1) - Immediate find (root node)")
    print(f"   AVERAGE CASE: O(log n) - Typical search")
    print(f"   WORST CASE: O(log n) - Deepest node")
    print(f"   NOT FOUND: O(log n) - Searches until leaf")
    print("\nEnter 'quit' to exit\n")
    
    while True:
        user_input = input("\nEnter Book ID to search: ").strip()
        
        if user_input.lower() == 'quit':
            break
            
        try:
            book_id = int(user_input)
            
            # Search and time it
            start_time = time.perf_counter()
            result, comparisons = tree.search(book_id)
            search_time = time.perf_counter() - start_time
            max_possible_comparisons = tree._get_height(tree.root)
            
            # Determine which case
            if result is None:
                case = "NOT FOUND CASE"
                complexity = "O(log n)"
            elif book_id == root_id:
                case = "BEST CASE"
                complexity = "O(1)"
            elif comparisons == max_possible_comparisons:
                case = "WORST CASE"
                complexity = "O(log n)"
            else:
                case = "AVERAGE CASE"
                complexity = "O(log n)"
            
            # Display results
            # Display results - BOOK DETAILS FIRST
            if result:
                display_title = result.title[:50] + "..." if len(result.title) > 50 else result.title
                print(f"\n📚 BOOK FOUND:")
                print(f"   ID: {result.book_id}")
                print(f"   Title: {display_title}")
                print(f"   Author: {result.authors}")
            else:
                print(f"\n❌ BOOK NOT FOUND: ID {book_id}")

            # Then show the performance analysis
            print(f"\n📊 PERFORMANCE ANALYSIS:")
            print(f"   Case: {case}")
            print(f"   Complexity: {complexity}")
            print(f"   Time: {search_time * 1000:.6f} ms")
            print(f"   Comparisons: {comparisons}")
                
        except ValueError:
            print("❌ Please enter a valid number")

# ADD THIS FUNCTION:
def quick_performance_test():
    """Simple performance table generator"""
    books = load_books_csv('books.csv')
    if not books:
        books = [(i, f"Book {i}", f"Author {i}") for i in range(10000)]
    
    tree_sizes = [100, 500, 1000, 5000]  # Change these as needed
    
    print("\nRED-BLACK TREE SEARCH PERFORMANCE")
    print("Input Size | Time 1(μs) | Time 2(μs) | Time 3(μs) | Time 4(μs) | Time 5(μs)")
    print("-" * 80)
    
    for size in tree_sizes:
        tree = RedBlackTree()
        for i in range(size):
            book_id, title, authors = books[i]
            tree.insert(book_id, title, authors)
        
        times = []
        for i in range(5):  # 5 trials
            search_id = books[random.randint(0, size-1)][0]
            start_time = time.perf_counter()
            tree.search(search_id)
            end_time = time.perf_counter()
            times.append((end_time - start_time) * 1_000_000)
        
        time_str = " | ".join(f"{t:.1f}" for t in times)
        print(f"{size:^10} | {time_str}")


# Run the interactive search
if __name__ == "__main__":
    interactive_search()
    quick_performance_test() 
