import re
import math
from typing import Dict, List, Tuple

class RecurrenceAnalyzer:
    def __init__(self):
        self.patterns = {
            'divide_and_conquer': r'T\(n\)\s*=\s*a\s*T\(n/b\)\s*\+\s*f\(n\)',
            'linear': r'T\(n\)\s*=\s*T\(n-1\)\s*\+\s*f\(n\)',
            'multiple_recursion': r'T\(n\)\s*=\s*a\s*T\(n-1\)\s*\+\s*b\s*T\(n-2\)',
            'master_theorem': r'T\(n\)\s*=\s*(\d+)\s*T\(n/(\d+)\)\s*\+\s*Θ\(n\^(\d+)\)'
        }
    
    def parse_recurrence(self, recurrence: str) -> Dict:
        """Parse recurrence relation and extract parameters"""
        recurrence = recurrence.replace(' ', '').lower()
        
        # Try to match different patterns
        if 't(n)=a*t(n/b)+f(n)' in recurrence:
            return {'type': 'divide_and_conquer', 'pattern': 'generic'}
        
        # Master theorem pattern
        master_match = re.search(r't\(n\)=(\d+)t\(n/(\d+)\)\+θ\(n\^(\d+)\)', recurrence)
        if master_match:
            a, b, k = map(int, master_match.groups())
            return {'type': 'master_theorem', 'a': a, 'b': b, 'k': k}
        
        # Linear recurrence
        linear_match = re.search(r't\(n\)=t\(n-1\)\+θ\(n\^(\d+)\)', recurrence)
        if linear_match:
            k = int(linear_match.group(1))
            return {'type': 'linear', 'k': k}
        
        # Multiple recursion
        multi_match = re.search(r't\(n\)=(\d+)t\(n-1\)\+(\d+)t\(n-2\)', recurrence)
        if multi_match:
            a, b = map(int, multi_match.groups())
            return {'type': 'multiple_recursion', 'a': a, 'b': b}
        
        return {'type': 'unknown'}
    
    def solve_master_theorem(self, a: int, b: int, k: int) -> str:
        """Solve using Master Theorem"""
        log_b_a = math.log(a) / math.log(b)
        
        if abs(log_b_a - k) < 1e-10:  # Case 2
            complexity = f"Θ(n^{k} log n)"
        elif log_b_a > k:  # Case 1
            complexity = f"Θ(n^{log_b_a:.1f})"
        else:  # Case 3
            complexity = f"Θ(n^{k})"
        
        return complexity
    
    def solve_linear_recurrence(self, k: int) -> str:
        """Solve linear recurrence T(n) = T(n-1) + f(n)"""
        if k == 0:
            return "Θ(n)"
        elif k == 1:
            return "Θ(n²)"
        else:
            return f"Θ(n^{k+1})"
    
    def solve_multiple_recursion(self, a: int, b: int) -> str:
        """Solve multiple recursion T(n) = aT(n-1) + bT(n-2)"""
        # Characteristic equation: r² - a*r - b = 0
        discriminant = a*a + 4*b
        
        if discriminant > 0:
            r1 = (a + math.sqrt(discriminant)) / 2
            complexity = f"Θ({r1:.2f}ⁿ)"
        elif discriminant == 0:
            r = a / 2
            complexity = f"Θ(n * {r:.2f}ⁿ)"
        else:
            complexity = "Θ(rⁿ) where r is complex root"
        
        return complexity
    
    def analyze_complexity(self, recurrence: str) -> Tuple[str, str]:
        """Analyze recurrence relation and return time complexity"""
        parsed = self.parse_recurrence(recurrence)
        
        if parsed['type'] == 'master_theorem':
            complexity = self.solve_master_theorem(parsed['a'], parsed['b'], parsed['k'])
            explanation = f"Master Theorem: a={parsed['a']}, b={parsed['b']}, k={parsed['k']}"
        
        elif parsed['type'] == 'linear':
            complexity = self.solve_linear_recurrence(parsed['k'])
            explanation = f"Linear recurrence with f(n)=Θ(n^{parsed['k']})"
        
        elif parsed['type'] == 'multiple_recursion':
            complexity = self.solve_multiple_recursion(parsed['a'], parsed['b'])
            explanation = f"Multiple recursion: T(n)={parsed['a']}T(n-1)+{parsed['b']}T(n-2)"
        
        elif parsed['type'] == 'divide_and_conquer':
            complexity = "Use Master Theorem with specific a, b, f(n)"
            explanation = "Generic divide and conquer pattern"
        
        else:
            complexity = "Cannot determine"
            explanation = "Unrecognized recurrence pattern"
        
        return complexity, explanation

def main():
    analyzer = RecurrenceAnalyzer()
    
    print("Shubhangi's Recurrence Relation Analyzer")
    print("=" * 50)
    
    # Test cases with common recurrence relations
    test_cases = [
        "T(n) = 2T(n/2) + Θ(n^1)",  # Merge Sort
        "T(n) = T(n-1) + Θ(n^1)",   # Simple loop
        "T(n) = T(n-1) + Θ(n^0)",   # Another simple case
        "T(n) = 3T(n/2) + Θ(n^1)",  # Strassen's algorithm
        "T(n) = 2T(n-1) + 1T(n-2)", # Fibonacci-like
        "T(n) = 4T(n/2) + Θ(n^2)",  # Another master theorem case
    ]
    
    print("\nAnalyzing Common Recurrence Relations:")
    print("-" * 50)
    
    for i, recurrence in enumerate(test_cases, 1):
        print(f"\n{i}. Recurrence: {recurrence}")
        complexity, explanation = analyzer.analyze_complexity(recurrence)
        print(f"   Time Complexity: {complexity}")
        print(f"   Explanation: {explanation}")
    
    # Interactive mode
    print("\n" + "=" * 50)
    print("Interactive Mode - Enter your own recurrence relations")
    print("Enter 'quit' to exit")
    print("=" * 50)
    
    while True:
        user_input = input("\nEnter recurrence relation: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            break
        
        if not user_input:
            continue
        
        try:
            complexity, explanation = analyzer.analyze_complexity(user_input)
            print(f"\nRecurrence: {user_input}")
            print(f"Time Complexity: {complexity}")
            print(f"Explanation: {explanation}")
        except Exception as e:
            print(f"Error analyzing recurrence: {e}")
            print("Please use formats like:")
            print("  T(n) = 2T(n/2) + Θ(n^1)")
            print("  T(n) = T(n-1) + Θ(n^1)")
            print("  T(n) = aT(n-1) + bT(n-2)")

def analyze_common_algorithms():
    """Analyze time complexity of common algorithms"""
    analyzer = RecurrenceAnalyzer()
    
    common_algorithms = {
        "Merge Sort": "T(n) = 2T(n/2) + Θ(n^1)",
        "Binary Search": "T(n) = T(n/2) + Θ(n^0)",
        "Quick Sort (avg)": "T(n) = 2T(n/2) + Θ(n^1)",
        "Fibonacci (naive)": "T(n) = T(n-1) + T(n-2)",
        "Tower of Hanoi": "T(n) = 2T(n-1) + Θ(n^0)",
        "Strassen's Matrix": "T(n) = 7T(n/2) + Θ(n^2)",
    }
    
    print("\nCommon Algorithms Analysis:")
    print("=" * 50)
    
    for algo, recurrence in common_algorithms.items():
        complexity, explanation = analyzer.analyze_complexity(recurrence)
        print(f"\n{algo}:")
        print(f"  Recurrence: {recurrence}")
        print(f"  Time Complexity: {complexity}")

if __name__ == "__main__":
    main()
    analyze_common_algorithms()