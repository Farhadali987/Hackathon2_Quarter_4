'use client';

import Navbar from '../navbar';

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <>
      <Navbar />
      <div className="py-6">
        {children}
      </div>
    </>
  );
}