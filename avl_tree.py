class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def insert(self, root, key):
        # 1. Perform normal BST insertion
        if not root:
            return AVLNode(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        # 2. Update the height of the ancestor node
        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))

        # 3. Get the balance factor
        balance = self.get_balance(root)

        # 4. If the node is unbalanced, then try out the 4 cases

        # Case 1 - Left Left
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # Case 2 - Right Right
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # Case 3 - Left Right
        # balance > 1 means left subtree is too tall.
        # key > root.left.key means the new node is in the INNER right child of the left subtree.
        #
        # Visual Example (Left-Right Bend):
        #      z (root)           z                x
        #     /                  /               /   \
        #    y      Step 1      x     Step 2    y     z
        #     \    ------>     /     ------>
        #      x (inner)      y
        #
        if balance > 1 and key > root.left.key:
            # Step 1: Left rotate the child (y) to turn the "bend" into a straight line (x-y).
            root.left = self.left_rotate(root.left)
            # Step 2: Right rotate the root (z) to finish balancing.
            return self.right_rotate(root)

        # Case 4 - Right Left
        # balance < -1 means right subtree is too tall.
        # key < root.right.key means the new node is in the INNER left child of the right subtree.
        #
        # Visual Example (Right-Left Bend):
        #      z (root)           z                x
        #       \                  \             /   \
        #        y    Step 1        x   Step 2  z     y
        #       /    ------>       /   ------>
        #      x (inner)          y
        #
        if balance < -1 and key < root.right.key:
            # Step 1: Right rotate the child (y) to straighten into Right-Right.
            root.right = self.right_rotate(root.right)
            # Step 2: Left rotate the root (z) to finish balancing.
            return self.left_rotate(root)

        return root

    def left_rotate(self, z):
        y = z.right
        T2 = y.left

        # Perform rotation
        y.left = z
        z.right = T2

        # Update heights
        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        # Return the new root
        return y

    def right_rotate(self, z):
        """
        Performs a Right Rotation.

        Visual Representation (Left-Left Case):

             z                                      y
            / \                                   /   \
           y   ...     Right Rotate (z)          x     z
          / \          - - - - - - - ->               / \
         x   T3                                     T3  ...

        Logic:
        1. y (left child) promotes to root.
        2. z (old root) demotes to right child.
        3. T3 (y's right) passes over to become z's left.
        """
        y = z.left
        T3 = y.right

        # Perform rotation
        # 1. y moves up to become the new root.
        #    Since y < z, z must become y's right child.
        y.right = z
        
        # 2. What about T3 (y's old right child)?
        #    T3 was displaced because z took its spot.
        #    Since y < T3 < z, T3 naturally fits as z's left child.
        z.left = T3

        # Update heights
        # z is now a child, so update its height first (base of calculation).
        z.height = 1 + max(self.get_height(z.left),
                           self.get_height(z.right))
        # y is the new parent, so update its height last (depends on z's new height).
        y.height = 1 + max(self.get_height(y.left),
                           self.get_height(y.right))

        # Return the new root
        return y

    def get_height(self, root):
        if not root:
            return 0
        return root.height

    def get_balance(self, root):
        if not root:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    def preOrder(self, root):
        if not root:
            return
        print("{0} ".format(root.key), end="")
        self.preOrder(root.left)
        self.preOrder(root.right)
