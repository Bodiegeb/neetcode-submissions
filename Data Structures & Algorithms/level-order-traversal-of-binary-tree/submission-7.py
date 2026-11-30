# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        ans = []
        queue.append(root)
        while queue:
            build = []
            for _ in range(len(queue)):
                node = queue.popleft()
                if node:
                    build.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            if build:
                ans.append(build)
        return ans
