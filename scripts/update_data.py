#!/usr/bin/env python3
"""Prevent private AMC data from being embedded in the public GitHub Pages bundle.

Secure imports must write to Supabase through an authenticated server-side process.
This legacy script intentionally refuses to write property records into index.html.
"""
raise SystemExit(
    "Da khoa luong nhung du lieu Excel vao index.html de tranh lo thong tin noi bo. "
    "Hay su dung quy trinh import Supabase bao mat."
)
