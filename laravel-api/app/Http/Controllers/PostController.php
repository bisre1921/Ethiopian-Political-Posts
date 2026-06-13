<?php

namespace App\Http\Controllers;

use App\Models\Post;
use Illuminate\Http\Request;

class PostController
{
    public function index(Request $request)
    {
        try {
            $classification = $request->get('classification');
            
            $query = Post::orderBy('post_date', 'desc');
            
            if ($classification && in_array($classification, ['information', 'incident'])) {
                $query->where('classification', $classification);
            }
            
            $posts = $query->get();
            
            return response()->json([
                'success' => true,
                'count' => $posts->count(),
                'data' => $posts
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching posts'
            ], 500);
        }
    }
}
