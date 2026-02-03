// frontend/src/middleware.ts
import { NextRequest, NextResponse } from 'next/server';

// List of public routes that don't require authentication
const publicRoutes = ['/', '/signup', '/signin'];

export function middleware(request: NextRequest) {
  // Check if the route is public
  const isPublicRoute = publicRoutes.some(route =>
    request.nextUrl.pathname === route ||
    request.nextUrl.pathname.startsWith(`${route}/`)
  );

  // Get the token from cookies (in a real app, you'd check the actual auth token)
  const token = request.cookies.get('token')?.value;

  // If user is not authenticated and trying to access a protected route
  if (!isPublicRoute && !token) {
    // Redirect to login page
    return NextResponse.redirect(new URL('/signin', request.url));
  }

  // Allow the request to proceed
  return NextResponse.next();
}

// Specify which paths the middleware should run for
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
};