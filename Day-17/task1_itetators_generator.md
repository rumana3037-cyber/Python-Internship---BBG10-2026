
## 1.What is the difference between a normal function that uses return and a generator function that uses yield?
    -->A normal function with return computes and sends back a single final value and immediately terminates, losing its local state. A generator function with yield pauses its execution, sends back one value at a time, and remembers where it left off so it can resume from that exact point on the next call.  

## 2.Why are generators more memory-efficient than lists when working with large data?
    -->A list creates and stores all elements in memory at once, which consumes large amounts of RAM for big datasets. A generator computes and produces only one item on demand when requested, using almost constant memory regardless of how large the sequence is.