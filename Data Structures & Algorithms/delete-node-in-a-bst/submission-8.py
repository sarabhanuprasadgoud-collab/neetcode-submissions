# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return root

        parent = None
        cur = root

        # Find the node to delete
        while cur and cur.val != key:
            parent = cur
            if key > cur.val:
                cur = cur.right
            elif key <= cur.val:
                cur = cur.left

        if not cur:
            return root

        # Node with only one child or no child
        if not cur.left or not cur.right:

            if cur.left:
                child = cur.left
            else:
                child = cur.right
            
            if not parent:
                return child

            if parent.left == cur:
                parent.left = child
            else:
                parent.right = child

        else:
            # Node with two children
            par = None # parent of right subTree min node
            del_node = cur
            cur = cur.right
            while cur.left:
                par = cur
                cur = cur.left

            if par: # if there is a left traversal
                par.left = cur.right
                cur.right = del_node.right

            cur.left = del_node.left

            if not parent:
                return cur

            if parent.left == del_node:
                parent.left = cur
            else:
                parent.right = cur
            
        return root