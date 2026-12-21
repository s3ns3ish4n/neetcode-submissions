# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        mapp = {val:i for i, val in enumerate(inorder)}
        cur_index = 0

        def build(left, right):
            nonlocal cur_index
            if left>right:
                return None
            
            root = preorder[cur_index]
            cur_index += 1

            rootInInOrder = mapp[root]
            newTree = TreeNode(root)

            newTree.left = build(left, rootInInOrder-1)
            newTree.right = build(rootInInOrder+1, right)

            return newTree
        
        return build(0, len(inorder)-1)

        