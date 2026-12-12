# Module 0 — Diagnostic quiz

Time-box: 90 minutes. No searching. Write your answers in a separate file and hand them to your mentor. This quiz calibrates the program to you; it is not a pass/fail test.

## A. Linear algebra
1. Give the result of multiplying the 2×2 matrix [[0, −1], [1, 0]] by the vector (2, 1). What does this matrix do geometrically?
2. A 3×3 matrix R satisfies RᵀR = I. Show that R preserves the length of every vector. Which extra condition separates rotations from reflections, and what is R⁻¹?
3. For A (m×n) with m > n and full column rank, write the normal equations for min ‖Ax − b‖².
4. What are the eigenvalues of a 3×3 rotation matrix by angle θ about some axis?
5. What does the rank of a covariance matrix tell you about the underlying random vector?
6. Compute the cross product (1, 0, 0) × (0, 1, 0). Write the 3×3 matrix [a]ₓ such that [a]ₓ b = a × b.

## B. Probability and statistics
7. X ~ N(μ, σ²). What is the distribution of aX + b?
8. Two independent Gaussian estimates of the same scalar have variances 4 and 1. What is the variance of their optimal (inverse-variance weighted) fusion?
9. A test for a condition with 1 % prevalence is positive in 95 % of cases that have it and in 5 % of cases that do not. A sample tests positive: what is the probability it has the condition? Which rule did you use, and which term is the prior?
10. A 3-D zero-mean Gaussian error e with covariance P: what is the distribution of eᵀP⁻¹e?
11. You report a mean error from 5 runs. Name two things you would add so that the number is interpretable.
12. From 30 runs you report a mean ATE of 1.9 m with a 95 % confidence interval. A colleague wants to know how far off the *next single run* could be. Is your interval the right one to give them? Why or why not, and which interval is wider?

## C. C++ and Eigen
13. What is printed?
    ```cpp
    std::vector<int> v{1, 2, 3};
    for (auto x : v) x *= 2;
    std::cout << v[0] + v[1] + v[2];
    ```
14. Explain the ownership semantics of `std::unique_ptr<T>` vs `std::shared_ptr<T>`, and when to pass `const T&` vs `T` vs `T&&`.
15. What is wrong with returning a reference to a local variable?
16. Write a function template `clamp01(T x)` that clamps any arithmetic type to [0, 1].
17. A loop creates an `Eigen::VectorXd` of size 3 for each of a million points. Why may it run much slower than the same loop with `Eigen::Vector3d`?
18. `Eigen::Quaterniond q(w, x, y, z)` takes the scalar part first. A colleague reads quaternions stored in a file as x, y, z, w and passes the four numbers to this constructor in file order. What rotation does the identity from the file become? How would a test catch this?
19. What does `auto` capture when used with an Eigen expression such as `auto c = a + b;`, and why can that be a problem?
20. A function takes `const Pose& p` and calls `p.normalize()`, which fails to compile. Why? What do you change, and where, depending on whether `normalize` modifies the pose?

## D. Tools
21. Write a shell one-liner that counts the lines containing "ERROR" in all `*.log` files under the current directory.
22. What is the difference between `git merge` and `git rebase`? When should you avoid rebasing?
23. How would you find which commit introduced a bug that a test now catches?

## E. Cameras and images
24. A camera with a focal length of 700 pixels looks at a person 1.8 m tall standing 20 m away, facing the camera. About how many pixels tall is the person in the image?
25. Why can one photograph not tell you how far away an object is, while two photographs taken from different positions can?
26. An image is stored as a 2-D array `img[i, j]`. If a pixel's coordinates are written (u, v) with u to the right and v downwards, which of i and j is u, and where is the origin?
