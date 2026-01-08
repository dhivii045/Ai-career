import React from 'react';
import { motion } from 'framer-motion';

const Layout = ({ children }) => {
    return (
        <div className="min-h-screen bg-dark text-white selection:bg-primary selection:text-white">
            <nav className="fixed top-0 left-0 right-0 z-50 bg-dark/80 backdrop-blur-md border-b border-white/10">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="flex items-center justify-between h-16">
                        <div className="flex-shrink-0 font-bold text-2xl tracking-tighter bg-gradient-to-r from-primary to-secondary bg-clip-text text-transparent">
                            Adviser.AI
                        </div>
                        <div className="hidden md:block">
                            <div className="ml-10 flex items-baseline space-x-4">
                                <a href="/" className="hover:text-primary transition-colors px-3 py-2 rounded-md text-sm font-medium">Home</a>
                                <a href="#features" className="hover:text-primary transition-colors px-3 py-2 rounded-md text-sm font-medium">Features</a>
                                <a href="/login" className="bg-primary hover:bg-primary/90 text-white px-4 py-2 rounded-full text-sm font-medium transition-all shadow-lg shadow-primary/25">
                                    Get Started
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            </nav>
            <main className="pt-16">
                {children}
            </main>
        </div>
    );
};

export default Layout;
