# 1. 단순 연결 리스트 구현
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.count = 0

    def insert(self, position, data):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            idx = 0
            while current.next is not None and (position != -1 and idx < position - 1):
                current = current.next
                idx += 1
            new_node.next = current.next
            current.next = new_node
        self.count += 1

    def delete(self, data):
        current = self.head
        previous = None
        while current is not None:
            if current.data == data:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                self.count -= 1
                return True
            previous = current
            current = current.next
        return False

    def get_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result


# 2. 원형 연결 리스트 구현
class CircularNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularList:
    def __init__(self):
        self.head = None
        self.current = None

    def insert(self, data):
        new_node = CircularNode(data)
        if not self.head:
            self.head = new_node
            new_node.next = self.head
        else:
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head
        if self.current is None:
            self.current = self.head

    def delete(self, data):
        if not self.head:
            return False
        curr = self.head
        prev = None
        while True:
            if curr.data == data:
                if prev:
                    prev.next = curr.next
                    if curr == self.head:
                        self.head = prev.next
                else:
                    if curr.next == self.head:
                        self.head = None
                        self.current = None
                    else:
                        last = self.head
                        while last.next != self.head:
                            last = last.next
                        self.head = curr.next
                        last.next = self.head
                return True
            prev = curr
            curr = curr.next
            if curr == self.head:
                break
        return False

    def get_next(self):
        if not self.current:
            return None
        data = self.current.data
        self.current = self.current.next
        return data

    def search(self, data):
        if not self.head:
            return False
        curr = self.head
        while True:
            if curr.data == data:
                return True
            curr = curr.next
            if curr == self.head:
                break
        return False


# 실행 테스트 (코랩/로컬 공용)
if __name__ == '__main__':
    # 과제 1 테스트
    print('--- 단순 연결 리스트 테스트 ---')
    linkedlist = LinkedList()
    linkedlist.insert(0, 'First Song')
    linkedlist.insert(-1, 'Last Song')
    linkedlist.insert(1, 'Middle Song')
    print('목록:', linkedlist.get_list())
    
    # 과제 2 테스트
    print('\n--- 원형 연결 리스트 테스트 ---')
    circularlist = CircularList()
    music_files = ['track1.mp3', 'track2.mp3', 'track3.mp3']
    for file in music_files:
        circularlist.insert(file)
    
    print('검색 결과 (track2.mp3):', circularlist.search('track2.mp3'))
    print('연속 재생 시작:')
    for _ in range(4):
        print('재생:', circularlist.get_next())
