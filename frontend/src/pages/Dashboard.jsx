import React from 'react';
import ChatInterface from '../components/ChatInterface';
import { motion } from 'framer-motion';

const Dashboard = () => {
    return (
        <div className="min-h-[calc(100vh-64px)] p-4 sm:p-6 lg:p-8">
            <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-3 gap-8">
                {/* Main Content Area */}
                <div className="lg:col-span-2 space-y-8">
                    {/* Welcome Section */}
                    <motion.div
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="bg-white/5 border border-white/10 rounded-2xl p-6 backdrop-blur-sm"
                    >
                        <h1 className="text-2xl font-bold mb-2">Welcome back, Student</h1>
                        <p className="text-gray-400">You are on track to complete your Python certification. Keep it up!</p>

                        <div className="mt-6 flex gap-4">
                            <div className="flex-1 bg-dark/50 p-4 rounded-xl border border-white/5">
                                <div className="text-2xl font-bold text-primary">85%</div>
                                <div className="text-sm text-gray-400">Course Progress</div>
                            </div>
                            <div className="flex-1 bg-dark/50 p-4 rounded-xl border border-white/5">
                                <div className="text-2xl font-bold text-secondary">12</div>
                                <div className="text-sm text-gray-400">Hours Learned</div>
                            </div>
                        </div>
                    </motion.div>

                    {/* Chat Section */}
                    <div className="h-[600px]">
                        <ChatInterface />
                    </div>
                </div>

                {/* Sidebar */}
                <div className="space-y-8">
                    {/* Goals Widget */}
                    <motion.div
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: 0.2 }}
                        className="bg-white/5 border border-white/10 rounded-2xl p-6"
                    >
                        <h2 className="font-bold mb-4">Current Goals</h2>
                        <ul className="space-y-3">
                            {["Complete Python Basics", "Build a Calculator", "Learn SQL"].map((goal, i) => (
                                <li key={i} className="flex items-center gap-3 text-sm text-gray-300">
                                    <div className="w-2 h-2 rounded-full bg-secondary" />
                                    {goal}
                                </li>
                            ))}
                        </ul>
                    </motion.div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
