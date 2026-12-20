# CS 340 – Database Management and Visualization Portfolio Reflection

## Writing Maintainable, Readable, and Adaptable Programs

I write programs that are maintainable, readable, and adaptable by organizing code into separate functions and modules, using clear variable names, and adding comments where they help explain the purpose of the code. One example from this course was the CRUD Python module I created for the Grazioso Salvare project. I used an `AnimalShelter` class to organize the Create, Read, Update, and Delete operations for the MongoDB animal database. Separating these operations into their own methods made the code easier to understand, test, troubleshoot, and reuse.

One advantage of this approach was that I could connect the dashboard to the database without having to rewrite the database operations throughout the application. In Project Two, I imported the CRUD module and used its read method to retrieve animal records and apply the different rescue filters. In the future, I could reuse this module in other applications that need to store, retrieve, update, or delete information from a MongoDB database. I could also adapt it to work with different collections or database projects.

## Approaching Problems as a Computer Scientist

My approach to solving problems as a computer scientist starts with understanding what the client needs and breaking those requirements into smaller, manageable tasks. For the Grazioso Salvare project, I first needed to understand how the organization would use animal shelter data to identify suitable dogs for different rescue operations. I then translated those requirements into MongoDB queries and connected them to an interactive Python dashboard.

I created separate filters for Water Rescue, Mountain or Wilderness Rescue, and Disaster or Individual Tracking. Each filter used specific requirements involving animal breed, sex, and age. I also incorporated an interactive data table, a breed distribution pie chart, and a geolocation map so users could explore the information in different ways.

This project was different from some of my previous programming assignments because it required multiple components to work together. Instead of focusing only on writing code to solve an individual problem, I had to consider database organization, data retrieval, user interaction, and how the final application would support the client's daily operations. In future projects, I would use the same approach by gathering requirements first, organizing the data, developing reusable functions, testing queries, and making sure the finished application meets the client's needs.

## What Computer Scientists Do and Why Their Work Matters

Computer scientists develop software, design databases, solve technical problems, and create systems that help organizations work more efficiently. Their work matters because technology can turn large amounts of information into something useful that supports better decisions and improves everyday operations.

My work on the Grazioso Salvare project demonstrates how computer science can solve a real-world problem. The organization needed a way to identify animals that met specific requirements for different rescue operations. By connecting MongoDB to a Python dashboard, I created a tool that allows users to filter animal records, review breed information, and view an animal's location through an interactive map.

This type of application could help Grazioso Salvare spend less time manually searching through animal records and more time identifying potential candidates for rescue training. It also demonstrates how databases, programming, and data visualization can work together to support an organization's goals. Overall, this course helped me understand how to build applications that are not only functional but also useful to the people who depend on them.
