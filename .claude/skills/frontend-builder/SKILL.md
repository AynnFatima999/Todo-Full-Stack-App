---
name: frontend-builder
description: Build responsive pages, reusable components, and styled layouts. Use for modern web interfaces.
---

# Frontend Page & Component Design

## Instructions

1. **Layout structure**
   - Define page sections (header, main, footer)
   - Use a grid or flexbox layout for content alignment
   - Ensure responsive behavior for mobile, tablet, and desktop

2. **Components**
   - Buttons, cards, forms, modals, navbars
   - Reusable component structure with props (if using React/Vue/Next.js)
   - Component-specific styling and accessibility considerations

3. **Styling**
   - Use utility-first frameworks like Tailwind CSS or modular CSS
   - Maintain consistent color schemes, typography, and spacing
   - Add hover/focus states for interactive elements

4. **Animations**
   - Subtle fade-in and slide effects for content appearance
   - Hover transitions for buttons and cards
   - Smooth scrolling for in-page navigation

## Best Practices
- Mobile-first and responsive-first design
- Semantic HTML tags for better accessibility
- Minimize inline styles; use classes or CSS modules
- Reuse components to reduce code duplication

## Example Structure
```html
<!-- Page Layout -->
<div class="page flex flex-col min-h-screen">
  <!-- Header -->
  <header class="bg-primary text-white p-4 flex justify-between items-center">
    <h1 class="text-xl font-bold">Website Title</h1>
    <nav>
      <ul class="flex gap-4">
        <li><a href="#home" class="hover:underline">Home</a></li>
        <li><a href="#about" class="hover:underline">About</a></li>
        <li><a href="#contact" class="hover:underline">Contact</a></li>
      </ul>
    </nav>
  </header>

  <!-- Main Content -->
  <main class="flex-1 p-6 grid gap-6 md:grid-cols-2">
    <div class="card p-4 border rounded-lg shadow hover:shadow-lg transition">
      <h2 class="font-semibold text-lg">Card Title</h2>
      <p class="text-gray-600">Card content goes here...</p>
      <button class="mt-2 px-4 py-2 bg-primary text-white rounded hover:bg-primary-dark transition">Action</button>
    </div>
    <div class="card p-4 border rounded-lg shadow hover:shadow-lg transition">
      <h2 class="font-semibold text-lg">Another Card</h2>
      <p class="text-gray-600">More content goes here...</p>
      <button class="mt-2 px-4 py-2 bg-primary text-white rounded hover:bg-primary-dark transition">Action</button>
    </div>
  </main>

  <!-- Footer -->
  <footer class="bg-gray-800 text-white p-4 text-center">
    © 2026 Alina Ali. All rights reserved.
  </footer>
</div>
