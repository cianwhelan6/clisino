
import sys
import random
import time

class Node(object):
  def __init__(self, val):
    self.prev = None
    self.val = val
    self.next = None


class Column(object):
  def __init__(self):
    self.head = None
    self.tail = None

  def make_column(self, length):
    i = 0
    while i < length:
      cur = Node(getsymbol())
      if self.head:
        self.tail.next = cur
        self.tail.next.prev = self.tail
        self.tail = self.tail.next
      else:
        self.head = cur
        self.tail = self.head
      i += 1

class Spinner(object):
  def __init__(self):
    num = random.randrange(9) + 1



# SYMBOLS: @ # ? & % $ 7

symbols = {
  1 : "@",
  2 : "#",
  3 : "?",
  4 : "&",
  5 : "%",
  6 : "$",
  7 : "7",    
}

def getsymbol():
  num = random.randrange(6) + 1
  return symbols[num]


# chance variable scales the size of the machine and the probability of actually winning.
# it is always three vertically



#rows = []
#i = 0
#while i < 3:
#  rows.append([getsymbol(), getsymbol(), getsymbol(), getsymbol(), getsymbol()])
#  i += 1
#
#for row in rows:
#  print(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} |")


# columns of doubley linked lists makes way more sense for this application.

col1 = Column()

col1.make_column(100)

cur = col1.head

while cur != None:
  print(cur.val)
  cur = cur.next


print("\n\n")

cur = col1.head

while cur != None:
  print(f"\r{cur.val}", end="", flush=True)
  time.sleep(.03)
  cur = cur.next

print("\n")


