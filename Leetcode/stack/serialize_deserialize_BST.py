import collections

# https://www.jiuzhang.com/problem/serialize-and-deserialize-bst/
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left, self.right = None, None

class Solution:
    def serialize(self, root):
        if not root:
            return '{}'
        p = [root]
        result = [root.val]
        while p:
            # new_p = []
            n = p[0]
            del(p[0])
            #for n in p:
            if n.left:
                p.append(n.left)
                result.append(n.left.val)
            else:
                result.append('#')

            if n.right:
                p.append(n.right)
                result.append(n.right.val)
            else:
                result.append('#')

            #p = new_p

        while result and result[-1] == '#':
            result.pop()
        # map 把每个int convert to string
        return '{' + ','.join(map(str, result)) + '}'

    def deserialize(self, data):
        if data == '{}':
            return
        # data[1:-1] remove 首位字符
        nodes = collections.deque([TreeNode(n) for n in data[1:-1].split(',')])
        root = nodes.popleft()
        p = [root]
        while p:
            new_p = []
            for n in p:
                if nodes:
                    left_node = nodes.popleft()
                    if left_node.val != '#':
                        n.left = left_node
                        new_p.append(n.left)
                    else:
                        n.left = None

                if nodes:
                    right_node = nodes.popleft()
                    if right_node.val != '#':
                        n.right = right_node
                        new_p.append(n.right)
                    else:
                        n.right = None

            p = new_p

        return root


# Your Codec object will be instantiated and called as such:
ser = Solution()
deser = Solution()
root = TreeNode(1)
#root.left = TreeNode(1)
root.right = TreeNode(2)
tree = ser.serialize(root)
# ans = deser.deserialize(tree)
print(tree)