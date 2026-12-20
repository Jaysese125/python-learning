What Are the enumerate() and zip() Functions and How Do They Work?

Tracking the Index of a for Loop
In previous lessons you learned how to work with the for loop, which is used to repeat a block of code once for each item in an iterable, such as a list. Here is an example of using a for loop to print each language from the languages list to the console:

languages = ['Spanish', 'English', 'Russian', 'Chinese']

for language in languages:
    print(language)

But what if you wanted to keep track of the index for each element? Well, one option is to create an index variable and increment it by 1 for each iteration of the loop, like this:

languages = ['Spanish', 'English', 'Russian', 'Chinese']

index = 0

for language in languages:
    print(f'Index {index} and language {language}')
    index += 1

Using the enumerate() Function
While that works, an easier way to do that is by using the enumerate() function. The enumerate() function keeps track of the index for an iterable and returns an enumerate object.

If we pass the languages list to the enumerate() function and convert its returned value into a list with the list() function, it looks like this:

languages = ['Spanish', 'English', 'Russian', 'Chinese']

list(enumerate(languages))
# [(0, 'Spanish'), (1, 'English'), (2, 'Russian'), (3, 'Chinese')]

Each entry in the enumerate object (now a list) is a tuple containing a count, followed by a value from the iterable passed to the enumerate() function.

Now, let's refactor the example from earlier to use the enumerate() function:

languages = ['Spanish', 'English', 'Russian', 'Chinese']

for index, language in enumerate(languages):
    print(f'Index {index} and language {language}')

We unpack the count and value for each tuple in the enumerate object into variables named index and language, respectively. Finally, both those variables are used in an f-string that's printed to the console in each iteration of the loop.

Index 0 and language Spanish
Index 1 and language English
Index 2 and language Russian
Index 3 and language Chinese

This removes the need for manually creating and updating an index variable.

This removes the need for manually creating and updating an index variable.

languages = ['Spanish', 'English', 'Russian', 'Chinese']

for index, language in enumerate(languages, 1):
    print(f'Index {index} and language {language}')

And here is what the result will look like in the console:

Index 1 and language Spanish
Index 2 and language English
Index 3 and language Russian
Index 4 and language Chinese

Using the zip() Function
So far we've only been iterating over one list. But what if you need to iterate over multiple iterables in parallel? Well, you can use the zip() function for that, which combines lists into pairs of elements and returns an iterator of tuples.

If we pass a list of developers and ids to the zip() function and convert its returned value into a list with the list() function, here's what it looks like: