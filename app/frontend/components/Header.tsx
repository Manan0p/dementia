import React from 'react'
import Link from 'next/link'
import { Button } from './ui/button'

export default function Header() {
  return (
    <header className="border-b border-border/40 bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="container flex h-16 items-center justify-between px-4">
        <div className="flex items-center space-x-2">
          <div className="h-8 w-8 rounded-lg bg-primary flex items-center justify-center">
            <span className="text-primary-foreground font-bold text-lg">M</span>
          </div>
          <span className="text-xl font-bold gradient-text">MindScreen</span>
        </div>
        <nav className="flex items-center space-x-6">
          <Link 
            href="/" 
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            Home
          </Link>
          <Link 
            href="/consent" 
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            Start Screening
          </Link>
          <a 
            href="http://localhost:8000/docs" 
            target="_blank" 
            rel="noreferrer"
            className="text-sm font-medium text-muted-foreground hover:text-foreground transition-colors"
          >
            API Docs
          </a>
          <select 
            aria-label="Language selector"
            className="bg-secondary text-secondary-foreground px-3 py-1 rounded-md text-sm border-0"
          >
            <option value="en">English</option>
            <option value="hi">हिंदी</option>
            <option value="pa">ਪੰਜਾਬੀ</option>
          </select>
          <Button size="sm" className="glow-effect">
            Get Started
          </Button>
        </nav>
      </div>
    </header>
  )
}
