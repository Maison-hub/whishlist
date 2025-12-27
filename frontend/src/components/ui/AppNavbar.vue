<template>
  <header class="bg-white border-b border-gray-200">
    <div class="max-w-6xl mx-auto px-6 h-14 flex items-center justify-between">
      <RouterLink
          to="/"
          class="text-lg font-semibold text-gray-900 tracking-tight"
      >
        Wishlist
      </RouterLink>
      <nav class="flex items-center gap-8 text-sm">
        <RouterLink
            to="/wishlist"
            class="text-gray-600 hover:text-gray-900 transition"
        >
          Wishlist
        </RouterLink>

        <RouterLink
            to="/login"
            class="text-gray-600 hover:text-gray-900 transition"
        >
          Login
        </RouterLink>

        <RouterLink
            to="/register"
            class="text-gray-900 font-medium hover:underline"
        >
          Sign up
        </RouterLink>
      </nav>

    </div>
  </header>
</template>
