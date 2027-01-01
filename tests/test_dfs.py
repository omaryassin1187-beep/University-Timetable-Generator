
from sample_data import load_sample_data, create_test_data
from algorithms.dfs import run_dfs


def main():

    

    data = load_sample_data()

    tests = [
        ("Easy", 2),
        ("Medium", 4),
        ("Hard", 6)
    ]

    print("\n========== DFS Tests ==========")

    for test_name, count in tests:

        problem = data.copy()
        problem["sessions"] = data["sessions"][:count]

        result = run_dfs(problem)
        metrics = result["metrics"]

        print(f"\n========== {test_name} ==========")

        print("Solution found:", result["success"])
        print("Schedule:", result["schedule"])
        print("Nodes visited:", metrics["nodes_visited"])
        print("Generated states:", metrics["generated_states"])
        print("Backtrack count:", metrics["backtrack_count"])
        print("Execution time:", metrics["execution_time"], "seconds")
        print("Current memory:", metrics["current_memory_mb"], "MB")
        print("Peak memory:", metrics["peak_memory_mb"], "MB")


   

    test_data = create_test_data()
    performance_problem = test_data["performance"]

    session_counts = [2, 4, 6, 8, 10, 12]

    print("\n========== Performance Tests ==========")

    print(
        f"{'Sessions':<12}"
        f"{'Success':<12}"
        f"{'Nodes':<12}"
        f"{'Generated':<15}"
        f"{'Backtracks':<15}"
        f"{'Time (sec)':<15}"
        f"{'Peak Memory (MB)':<18}"
    )

    for count in session_counts:

        problem = performance_problem.copy()

        problem["sessions"] = performance_problem["sessions"][:count]

        result = run_dfs(problem)

        metrics = result["metrics"]

        print(
            f"{count:<12}"
            f"{str(result['success']):<12}"
            f"{metrics['nodes_visited']:<12}"
            f"{metrics['generated_states']:<15}"
            f"{metrics['backtrack_count']:<15}"
            f"{metrics['execution_time']:<15.6f}"
            f"{metrics['peak_memory_mb']:<18.6f}"
        )

        # Print the schedule for each performance test
        print("Schedule:", result["schedule"])
        print("-" * 100)


    

    print("\n========== Backtracking Test ==========")

    backtracking_problem = test_data["backtracking"]

    result = run_dfs(backtracking_problem)

    metrics = result["metrics"]

    print("Solution found:", result["success"])
    print("Schedule:", result["schedule"])
    print("Nodes visited:", metrics["nodes_visited"])
    print("Generated states:", metrics["generated_states"])
    print("Backtrack count:", metrics["backtrack_count"])
    print("Execution time:", metrics["execution_time"], "seconds")
    print("Peak memory:", metrics["peak_memory_mb"], "MB")

    assert result["success"] == True
    assert metrics["backtrack_count"] > 0

    print("\nBacktracking test passed successfully!")


if __name__ == "__main__":
    main()


