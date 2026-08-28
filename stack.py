stack=[]
stack.append(10)
stack.append(20)
stack.append(30)
print(stack[-1])  #peek
print(stack.pop())
print(stack)


#reverse string using stack
l="Hello"
stack=list(l)
result=" "
while stack:
    result+=stack.pop()
print(result)

# implementing using queues
import queue
st=queue.LifoQueue()  #stack
st.put(10)
st.put(20)
st.put(30)
print(st.get()) #30
print(st.queue)


queue=[]
queue.append(102)
queue.append(203)
queue.append(301)
print(queue[-1])  #peek
print(queue.pop())
print(queue)

from collections import deque
dq=deque( )
dq.append(10)
dq.append(20)
dq.append(30)
dq.appendleft(40)
print(dq) 
print(dq.pop()) #right
print(dq.popleft()) #deleft

