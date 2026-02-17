import time
import random
import csv
import math
import statistics
import sys

 # =============================================#
    # RED-BLACK TREE
# =============================================#

class RBNode:
    def __init__(self, book_id, title, authors, color='RED'):
        self.book_id = book_id
        self.title = title
        self.authors = authors
        self.color = color
        self.left = None
        self.right = None
        self.parent = None

class RedBlackTree:
    def __init__(self):
        self.NIL = RBNode(-1, "", "", 'BLACK')
        self.root = self.NIL
        self.search_comparisons = 0
        
    def insert(self, book_id, title, authors):
        new_node = RBNode(book_id, title, authors)
        new_node.left = self.NIL
        new_node.right = self.NIL
        new_node.parent = self.NIL
        
        y = self.NIL
        x = self.root
        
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

    def search(self, book_id):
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
        if node == self.NIL:
            return 0
        return 1 + max(self._get_height(node.left), self._get_height(node.right))

# =============================================#
    #MEMORY USAGE CALCULATION
# =============================================#

    def calculate_memory_usage(self):
        """Calculate approximate memory usage of the entire tree"""
        def node_size(node):
            if node == self.NIL:
                return 0
            # Approximate size of one node
            size = sys.getsizeof(node)  # Node object itself
            size += sys.getsizeof(node.book_id)
            size += sys.getsizeof(node.title)
            size += sys.getsizeof(node.authors) 
            size += sys.getsizeof(node.color)
            # Pointers are included in object size
            return size
        
        def total_tree_size(node):
            if node == self.NIL:
                return 0
            return node_size(node) + total_tree_size(node.left) + total_tree_size(node.right)
        
        return total_tree_size(self.root)

# =============================================#
    #SPACE COMPLEXITY CALCULATION
# =============================================#
    def get_space_complexity_analysis(self, n):
        """Provide space complexity analysis"""
        actual_memory = self.calculate_memory_usage()
        theoretical_per_node = 150  # Estimated bytes per node (adjust based on your data)
        theoretical_total = n * theoretical_per_node
        
        return {
            'actual_memory_bytes': actual_memory,
            'actual_memory_kb': actual_memory / 1024,
            'actual_memory_mb': actual_memory / (1024 * 1024),
            'theoretical_estimate_bytes': theoretical_total,
            'nodes_count': n,
            'memory_per_node': actual_memory / n,
            'complexity': 'O(n)'
        }

# =============================================#
    #DATA SET LOAD 
# =============================================#

def load_books_csv(filename):
    books = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                book_id = row.get('book_id') or row.get('id') or row.get('bookID') or row.get('ISBN') or i
                title = row.get('title', f'Book {i}')
                authors = row.get('authors', 'Unknown Author')
                
                try:
                    book_id = int(book_id)
                except:
                    book_id = i
                
                books.append((book_id, title, authors))
        
        print(f"✅ Successfully loaded {filename} with {len(books)} rows")
        return books
    except FileNotFoundError:
        print(f"❌ {filename} not found!")
        return []
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return []

# =============================================#
    # TABLE 1: Case Comparison
# =============================================#
def print_case_comparison_table(cases_data, num_times=5):
    """Print Table 1: All 4 cases side by side with limited times"""
    print(f"\n{'=' * 80}")
    print("📋 TABLE 1: CASE COMPARISON FOR FULL DATASET (n=11127)")
    print(f"{'=' * 80}")
    
    # Header
    header = f"{'Time':<10} |"
    for case_name in ['Best Case', 'Worst Case', 'Average Case', 'Not Found']:
        header += f" {case_name:<15} |"
    print(header)
    
    # Separator
    separator = "-" * 10 + "|"
    for _ in range(4):
        separator += "-" * 17 + "|"
    print(separator)
    
    # Time rows (only first num_times)
    for i in range(num_times):
        row = f"Time {i+1} (µs) |"
        for case_name in ['BEST CASE', 'WORST CASE', 'AVERAGE CASE', 'NOT FOUND CASE']:
            if i < len(cases_data[case_name]['individual_times']):
                time_val = cases_data[case_name]['individual_times'][i]
                row += f" {time_val:<15.1f} |"
            else:
                row += f" {'-':<15} |"
        print(row)
    
    # Averages row
    print(separator)
    avg_row = f"{'Average':<10} |"
    for case_name in ['BEST CASE', 'WORST CASE', 'AVERAGE CASE', 'NOT FOUND CASE']:
        avg_time = cases_data[case_name]['avg_time']
        avg_row += f" {avg_time:<15.1f} |"
    print(avg_row)
    
    # Comparisons row
    print(separator)
    comp_row = f"{'Comparisons':<10} |"
    for case_name in ['BEST CASE', 'WORST CASE', 'AVERAGE CASE', 'NOT FOUND CASE']:
        avg_comp = cases_data[case_name]['avg_comparisons']
        comp_row += f" {avg_comp:<15.1f} |"
    print(comp_row)

# =============================================#
    # TABLE 2: Scalability Table
# =============================================#
def print_scalability_table(input_sizes, time_measurements, num_times=20):
    """Print Table 2: Scalability table with multiple input sizes"""
    print(f"\n{'=' * 80}")
    print("📋 TABLE 2: SCALABILITY ANALYSIS - AVERAGE CASE")
    print(f"{'=' * 80}")
    
    # Header
    header = f"{'Time':<10} |"
    for size in input_sizes:
        header += f" {size:<8} |"
    print(header)
    
    # Separator
    separator = "-" * 10 + "|"
    for _ in range(len(input_sizes)):
        separator += "-" * 10 + "|"
    print(separator)
    
    # Time rows
    for i in range(num_times):
        row = f"Time {i+1} (µs) |"
        for size_idx in range(len(input_sizes)):
            if i < len(time_measurements[size_idx]):
                time_val = time_measurements[size_idx][i]
                row += f" {time_val:<8.1f} |"
            else:
                row += f" {'-':<8} |"
        print(row)

# =============================================#
    # TABLE 3: Summary Table
# =============================================#
def print_summary_table(scalability_results):
    """Print Table 3: Experimental vs Theoretical TIME Comparison (in milliseconds)"""
    print(f"\n{'=' * 80}")
    print("📋 TABLE 3: EXPERIMENTAL VS THEORETICAL TIME COMPARISON (ms)")
    print(f"{'=' * 80}")
    
    print(f"{'Input Size':<12} {'Exp Time (ms)':<15} {'Theo Time (ms)':<15} {'Ratio':<12}")
    print(f"{'-' * 54}")
    
    for result in scalability_results:
        size = result['size']
        exp_time = result['avg_time_ms']
        theo_time = result['theoretical_ms']
        ratio = result['ratio_ms']
        
        print(f"{size:<12} {exp_time:<15.6f} {theo_time:<15.6f} {ratio:<12.4f}")
        
# =============================================#
    # RUNNING TIME TABLE 
# =============================================#
def print_running_times_table(input_sizes, time_measurements):
    """
    Print running times in the same tabular format as the sample
    
    Parameters:
    input_sizes - list of input sizes (e.g., [100, 500, 1000, 5000, 11128])
    time_measurements - 2D list where time_measurements[i] contains times for input_sizes[i]
    """
    
    # Print header
    header = "| Input size    |"
    for size in input_sizes:
        header += f" {size}   |"
    print(header)
    
    # Print separator line
    separator = "|" + "-" * 15 + "|"
    for _ in range(len(input_sizes)):
        separator += "-" * 5 + "|"
    print(separator)
    
    # Print each time measurement row
    num_measurements = len(time_measurements[0])
    for time_idx in range(num_measurements):
        row = f"| Time {time_idx + 1} (µs)    |"
        for size_idx in range(len(input_sizes)):
            time_val = time_measurements[size_idx][time_idx]
            row += f" {time_val}  |"
        print(row)
        
# =============================================#
    # Experiment func
# =============================================#

def experimental_analysis():
    """Main experimental analysis function"""
    print("=" * 80)
    print("🔬 RED-BLACK TREE SEARCH PERFORMANCE EXPERIMENTAL ANALYSIS")
    print("=" * 80)
    
    # Load books
    books = load_books_csv('books.csv')
    if not books:
        print("Using sample data instead...")
        books = [(i, f"Book Title {i}", f"Author {i % 50}") for i in range(1, 11129)]
    
    # Create tree with all books
    tree = RedBlackTree()
    print(f"\nBuilding Red-Black Tree with {len(books)} books...")
    
    start_build_time = time.perf_counter_ns()
    for book_id, title, authors in books:
        tree.insert(book_id, title, authors)
    build_time = (time.perf_counter_ns() - start_build_time) / 1000000
    
    tree_height = tree._get_height(tree.root)
    print(f"✅ Tree built successfully in {build_time:.2f} ms")
    print(f"📊 Tree Height: {tree_height}")
    print(f"📊 Total Books: {len(books)}")
    
    # Get important nodes for different cases
    root_id = tree.root.book_id
    
    # Find worst case node
    def find_deepest_node(node, current_depth, max_info):
        if node == tree.NIL:
            return
        if current_depth > max_info['depth']:
            max_info['depth'] = current_depth
            max_info['node_id'] = node.book_id
        find_deepest_node(node.left, current_depth + 1, max_info)
        find_deepest_node(node.right, current_depth + 1, max_info)
    
    max_info = {'depth': 0, 'node_id': None}
    find_deepest_node(tree.root, 1, max_info)
    
    if max_info['node_id']:
        worst_case_id = max_info['node_id']
        actual_depth = max_info['depth']
    else:
        worst_case_id = books[-1][0]
        actual_depth = tree_height
    
    # Get random IDs for average case
    average_case_ids = random.sample([b[0] for b in books], min(10, len(books)))
    
    print(f"\n🎯 Test Cases Identified:")
    print(f"   • Best Case (Root): ID {root_id}")
    print(f"   • Worst Case (Deepest Leaf): ID {worst_case_id} (Depth: {actual_depth})")
    print(f"   • Average Case: {len(average_case_ids)} randomly selected IDs")
    print(f"   • Not Found Case: IDs 99999, 99998, 99997")
    
# =========================================================================
    # Test scenarios 
# =========================================================================

    test_scenarios = [
        {
            'name': 'BEST CASE',
            'ids': [root_id],
            'repetitions': 5  # Only 5 for Table 1
        },
        {
            'name': 'WORST CASE', 
            'ids': [worst_case_id],
            'repetitions': 5
        },
        {
            'name': 'AVERAGE CASE',
            'ids': average_case_ids[:10],  # Use first 10 IDs for Table 1
            'repetitions': 1
        },
        {
            'name': 'NOT FOUND CASE',
            'ids': [99999, 99998, 99997],
            'repetitions': 2  # 3 IDs × 2 = 6 measurements
        }
    ]
    
    print(f"\n{'-' * 80}")
    print(f"🏃‍♂️ RUNNING TIME COMPLEXITY EXPERIMENTS...")
    print(f"{'-' * 80}")
    
    results = {}
    
    for scenario in test_scenarios:
        print(f"\n📊 Testing {scenario['name']}...")
        
        times = []
        comparisons_list = []
        individual_times = []
        
        for test_id in scenario['ids']:
            for i in range(scenario['repetitions']):
                
                #use of time.perf_counter_ns() for nanosecond precision#
                start_time = time.perf_counter_ns()
                result, comparisons = tree.search(test_id)
                end_time = time.perf_counter_ns()
                
                search_time = (end_time - start_time) / 1000
                times.append(search_time)
                comparisons_list.append(comparisons)
                individual_times.append(search_time)
        
        avg_time = statistics.mean(times)
        avg_comparisons = statistics.mean(comparisons_list)
        
        # Correct theoretical estimates for each case
        if scenario['name'] == 'BEST CASE':
            theoretical_comparisons = 1  # O(1) - just check root
            time_complexity = 'O(1)'
        elif scenario['name'] == 'WORST CASE':
            theoretical_comparisons = actual_depth
            time_complexity = 'O(log n)'
        else:  # AVERAGE CASE and NOT FOUND CASE
            theoretical_comparisons = math.log2(len(books))
            time_complexity = 'O(log n)'
        
        results[scenario['name']] = {
            'avg_time': avg_time,
            'avg_comparisons': avg_comparisons,
            'theoretical_comparisons': theoretical_comparisons,
            'ratio': avg_comparisons / theoretical_comparisons if theoretical_comparisons > 0 else 0,
            'time_complexity': time_complexity,
            'individual_times': individual_times[:5]  # Keep only first 5 for Table 1
        }
    
# =========================================================================
    # PRINT TABLE 1: All Cases Comparison
# =========================================================================
    print_case_comparison_table(results, num_times=5)

    
# =========================================================================
    # LARGE INPUTS SCALABILITY ANALYSIS - For Tables 2 & 3
# =========================================================================
    print(f"\n{'-' * 80}")
    print(f"📊 LARGE INPUTS SCALABILITY ANALYSIS")
    print(f"{'-' * 80}")

    input_sizes = [1000, 2500, 3000, 5000, 7500, 10000, 11127] #Change the inputs here for small input analysis
    scalability_results = []
    all_time_measurements = []
    
    # ------------------------------------------------------------
    # CRITICAL: Calculate time constant for LARGE inputs (using n=1000)
    # ------------------------------------------------------------
    print(f"\nCalculating baseline for large inputs...")

    baseline_size = 1000 #Change baseline here if inputs are small (to 5)
    baseline_tree = RedBlackTree()
    baseline_sample = books[:baseline_size]
    
    # Build baseline tree
    for book_id, title, authors in baseline_sample:
        baseline_tree.insert(book_id, title, authors)
    
    # Measure baseline time (average of 20 searches on SAME book)
    baseline_times = []
    baseline_id = random.choice([b[0] for b in baseline_sample])
    
    for _ in range(20):
        start_time = time.perf_counter_ns()
        result, comparisons = baseline_tree.search(baseline_id)
        end_time = time.perf_counter_ns()
        search_time = (end_time - start_time) / 1000  # µs
        baseline_times.append(search_time)
    
    baseline_avg_time = statistics.mean(baseline_times)
    baseline_avg_time_ms = baseline_avg_time / 1000  # Convert to ms
    time_constant_ms = baseline_avg_time_ms / math.log2(baseline_size)
    
    print(f"✅ Large inputs baseline (n={baseline_size}):")
    print(f"   Average time: {baseline_avg_time:.2f} µs = {baseline_avg_time_ms:.6f} ms")
    print(f"   log₂({baseline_size}) = {math.log2(baseline_size):.2f}")
    print(f"   Time constant: {time_constant_ms:.6f} ms per log unit")
    
# ------------------------------------------------------------
    # Test
# ------------------------------------------------------------
    for size_idx, size in enumerate(input_sizes):
        if size > len(books):
            continue
            
        print(f"\nTesting input size: {size}")
        
        # Create tree for this size
        small_tree = RedBlackTree()
        small_sample = books[:size]
        
        for book_id, title, authors in small_sample:
            small_tree.insert(book_id, title, authors)
        
        # Pick ONE random book from this tree
        all_ids_in_tree = [b[0] for b in small_sample]
        test_id = random.choice(all_ids_in_tree)
        
        times = []
        comparisons_list = []
        individual_times = []
        
        # Search for the SAME book 20 times
        for _ in range(20):
            start_time = time.perf_counter_ns()
            result, comparisons = small_tree.search(test_id)
            end_time = time.perf_counter_ns()
            
            search_time = (end_time - start_time) / 1000  # µs
            times.append(search_time)
            comparisons_list.append(comparisons)
            individual_times.append(search_time)
        
        avg_time = statistics.mean(times)
        avg_comparisons = statistics.mean(comparisons_list)
        theoretical = math.log2(size)
        
        # Calculate theoretical time estimate USING LARGE BASELINE
        theoretical_ms = theoretical * time_constant_ms
        avg_time_ms = avg_time / 1000
        
        # Store for Table 2 (keep 20 measurements)
        all_time_measurements.append(individual_times[:20])
        
        scalability_results.append({
            'size': size,
            'avg_time': avg_time,  # Keep in µs for Table 2
            'avg_time_ms': avg_time_ms,  # In ms for Table 3
            'avg_comparisons': avg_comparisons,
            'theoretical': theoretical,  # log2(n) for reference
            'theoretical_ms': theoretical_ms,  # In ms for Table 3
            'ratio': avg_comparisons / theoretical,
            'ratio_ms': avg_time_ms / theoretical_ms,
            'individual_times': individual_times
        })
        
# =========================================================================
    # PRINT TABLE 2: Scalability Table
# =========================================================================
    print_scalability_table(input_sizes, all_time_measurements, num_times=20)
    
# =========================================================================
    # PRINT TABLE 3: Summary Table
# =========================================================================
    print_summary_table(scalability_results)
    

# =========================================================================
    # SPACE COMPLEXITY ANALYSIS
# =========================================================================
    print(f"\n{'=' * 80}")
    print("💾 SPACE COMPLEXITY ANALYSIS")
    print(f"{'=' * 80}")
    
    space_analysis = tree.get_space_complexity_analysis(len(books))
    
    # Analyze space for different tree sizes
    print(f"\n📈 Space Complexity Scaling Analysis:")
    print(f"{'Tree Size':<12} {'Memory (KB)':<15} {'Memory per Node':<18} {'Complexity':<12}")
    print(f"{'-' * 60}")


    test_sizes = [1000, 2500, 3000, 5000, 7500, 10000, 11127] #Change to small input
    space_results = []
    
    for size in test_sizes:
        if size > len(books):
            continue
            
        test_tree = RedBlackTree()
        for i in range(size):
            test_tree.insert(books[i][0], books[i][1], books[i][2])
        
        space_info = test_tree.get_space_complexity_analysis(size)
        space_results.append({
            'size': size,
            'memory_kb': space_info['actual_memory_kb'],
            'per_node': space_info['memory_per_node']
        })
        
        print(f"{size:<12} {space_info['actual_memory_kb']:<15.2f} {space_info['memory_per_node']:<18.2f} O(n)")
    

if __name__ == "__main__":
    experimental_analysis()
