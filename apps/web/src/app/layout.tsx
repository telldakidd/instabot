import './globals.css';

export const metadata = {
  title: 'AgencyForge',
  description: 'AI Consultancy Operating System',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
