from avl_tree import AVLTree

def print_tree_structure(tree, root, desc):
    print(f"\n--- {desc} ---")
    print("Preorder traversal: ", end="")
    tree.preOrder(root)
    print("\nRoot Key: ", root.key if root else "None")

def demo_left_left():
    # Left Left Case -> Right Rotation
    # Insert 30, 20, 10
    print("\n--- Demo Left Left Case (Step by Step) ---")
    tree = AVLTree()
    root = None

    # Step 1: Insert 30
    #   30
    root = tree.insert(root, 30)
    print("Step 1: Inserted 30")

    # Step 2: Insert 20
    #     30
    #    /
    #  20
    root = tree.insert(root, 20)
    print("Step 2: Inserted 20")

    # Step 3: Insert 10 (Triggers LL Case)
    #       30 (BF=2)
    #      /
    #    20
    #   /
    # 10
    #
    # Fix: Right Rotation on 30
    # Result:
    #      20
    #     /  \
    #   10    30
    root = tree.insert(root, 10)
    print("Step 3: Inserted 10 (Triggered Right Rotation)")
    
    print_tree_structure(tree, root, "Left Left Case (Inserted 30, 20, 10)")
    # Expected: 20 is root, 10 left, 30 right

def demo_right_right():
    # Right Right Case -> Left Rotation
    # Insert 10, 20, 30
    print("\n--- Demo Right Right Case (Step by Step) ---")
    tree = AVLTree()
    root = None

    # Step 1: Insert 10
    #   10
    root = tree.insert(root, 10)
    print("Step 1: Inserted 10")

    # Step 2: Insert 20
    #   10
    #     \
    #      20
    root = tree.insert(root, 20)
    print("Step 2: Inserted 20")

    # Step 3: Insert 30 (Triggers RR Case)
    #   10 (BF=-2)
    #     \
    #      20
    #        \
    #         30
    #
    # Fix: Left Rotation on 10
    # Result:
    #      20
    #     /  \
    #   10    30
    root = tree.insert(root, 30)
    print("Step 3: Inserted 30 (Triggered Left Rotation)")

    print_tree_structure(tree, root, "Right Right Case (Inserted 10, 20, 30)")
    # Expected: 20 is root, 10 left, 30 right

def demo_left_right():
    print("\n--- Demo Left Right Case (Step by Step) ---")
    tree = AVLTree()
    root = None

    # --------------------------
    # Step 1: Insert 30
    # --------------------------
    # Tree Struct:
    #    30
    root = tree.insert(root, 30)
    print("Step 1: Inserted 30")

    # --------------------------
    # Step 2: Insert 10
    # --------------------------
    # Tree Struct:
    #      30
    #     /
    #   10
    root = tree.insert(root, 10)
    print("Step 2: Inserted 10")

    # --------------------------
    # Step 3: Insert 20
    # --------------------------
    # This triggers the Left-Right Case.
    #
    # A. Initial Insertion:
    #      30    (Balance Factor = 2) -> Critical Node
    #     /
    #   10       (Balance Factor = -1) -> Left Child is Right Heavy
    #     \
    #     20
    #
    # B. Fix: Left-Right Rotation
    #    1. Previous step (Left Child of Critical Node) is Right Heavy (-1).
    #    2. Perform LEFT ROTATION on the left child (10).
    #
    #       30
    #      /
    #    20
    #   /
    #  10
    #
    #    3. Now the critical node (30) is Left Heavy (2) and its Left Child (20) is Left Heavy (1).
    #    4. Perform RIGHT ROTATION on the critical node (30).
    #
    #       20
    #      /  \
    #    10    30
    #
    # Result: Balanced Tree
    root = tree.insert(root, 20)
    print("Step 3: Inserted 20 (Triggered LR Rotation)")

    print_tree_structure(tree, root, "Left Right Case (Inserted 30, 10, 20)")

def demo_right_left():
    # Right Left Case -> Right Rotation then Left Rotation
    # Insert 10, 30, 20
    print("\n--- Demo Right Left Case (Step by Step) ---")
    tree = AVLTree()
    root = None

    # Step 1: Insert 10
    #   10
    root = tree.insert(root, 10)
    print("Step 1: Inserted 10")

    # Step 2: Insert 30
    #   10
    #     \
    #      30
    root = tree.insert(root, 30)
    print("Step 2: Inserted 30")

    # Step 3: Insert 20 (Triggers RL Case)
    #    10 (BF=-2)
    #      \
    #       30 (BF=1) -> Right child is Left Heavy
    #      /
    #    20
    #
    # Fix: Right-Left Rotation
    # 1. Right Rotate 30:
    #    10
    #      \
    #       20
    #         \
    #          30
    # 2. Left Rotate 10:
    #       20
    #      /  \
    #    10    30
    root = tree.insert(root, 20)
    print("Step 3: Inserted 20 (Triggered RL Rotation)")

    print_tree_structure(tree, root, "Right Left Case (Inserted 10, 30, 20)")
    # Expected: 20 is root, 10 left, 30 right

def demo_heavy_mixed():
    # Mixed Heavy Example
    # Insert a sequence that triggers multiple rebalancing
    tree = AVLTree()
    root = None
    keys = [10, 20, 30, 40, 50, 25]
    # 10, 20, 30 -> RR -> Balance (20, 10, 30)
    # 20, 10, 30, 40 -> Balanced
    # 20, 10, 30, 40, 50 -> RR on subtree (30, 40, 50) -> Balance (40, 30, 50)
    # Tree becomes: 20 (left: 10, right: 40(l:30, r:50))
    # Insert 25 -> Insert under 30. Path: 40->30->25.
    # Check balance.
    
    print("\n--- Heavy Mixed Example (Inserting [10, 20, 30, 40, 50, 25]) ---")
    
    # 1. Insert 10, 20, 30 (RR Case -> Balanced 20(10, 30))
    root = tree.insert(root, 10)
    root = tree.insert(root, 20)
    root = tree.insert(root, 30)
    print("Inserted 10, 20, 30 -> Tree Balanced at 20")

    # 2. Insert 40 (Balanced)
    #      20
    #     /  \
    #   10    30
    #           \
    #            40
    root = tree.insert(root, 40)
    print("Inserted 40 -> Still Balanced")

    # 3. Insert 50 (RR Case on subtree 30)
    #      20
    #     /  \
    #   10    30 (BF=-2)
    #           \
    #            40
    #              \
    #               50
    # Fix: Left Rotate 30 -> 40(30, 50)
    # Result Tree:
    #       20
    #      /  \
    #    10    40
    #         /  \
    #       30    50
    root = tree.insert(root, 50)
    print("Inserted 50 -> Replaced subtree 30 with 40")

    # 4. Insert 25
    # Goes left of 30.
    # Current path: 20 -> 40 -> 30 -> 25
    #
    # Check Balance from bottom:
    # Node 30: Balanced (L:25, R:None), H=2. BF=1. OK.
    # Node 40: L:30(H=2), R:50(H=1). H=3. BF=1. OK.
    # Node 20: L:10(H=1), R:40(H=3). BF=-2. IMBALANCE!
    #
    # Root 20 is Right Heavy (BF=-2).
    # Right Child 40 is Left Heavy (30 has height 2, 50 has height 1 -> BF=1).
    #
    # This is RIGHT-LEFT Case on Root (20).
    #
    # Fix:
    # A. Right Rotate 40:
    #      (40)
    #      /  \
    #    30    50
    #   /
    # 25
    #
    #   -> Becomes:
    #       30
    #      /  \
    #    25    40
    #            \
    #             50
    #
    # B. Left Rotate 20:
    #      (20)
    #      /  \
    #    10    30...
    #
    #   -> Becomes:
    #         30
    #        /  \
    #      20    40
    #     /  \     \
    #   10    25    50
    root = tree.insert(root, 25)
    print("Inserted 25 -> Triggered Right-Left Rotation on Root")
    
    print_tree_structure(tree, root, "Final Heavy Mixed Tree")

if __name__ == "__main__":
    demo_left_left()
    demo_right_right()
    demo_left_right()
    demo_right_left()
    demo_heavy_mixed()
