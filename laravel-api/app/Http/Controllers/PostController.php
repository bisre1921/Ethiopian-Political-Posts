<?php

namespace App\Http\Controllers;

use App\Models\Post;
use Illuminate\Http\Request;
use Illuminate\Http\JsonResponse;

class PostController extends Controller
{
    /**
     * Get all posts or filter by classification type
     * 
     * @param Request $request
     * @return JsonResponse
     */
    public function index(Request $request): JsonResponse
    {
        try {
            // Get the type filter from query parameter
            $type = $request->query('type');

            // Build query
            $query = Post::orderBy('post_date', 'desc');

            // Apply filter if type is provided
            if ($type && in_array($type, ['information', 'incident'])) {
                $query->byType($type);
            }

            // Get posts
            $posts = $query->get();

            // Return response with success
            return response()->json([
                'success' => true,
                'count' => $posts->count(),
                'filter' => $type ?? 'all',
                'data' => $posts
            ], 200);

        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching posts',
                'error' => $e->getMessage()
            ], 500);
        }
    }

    /**
     * Get a single post by ID
     * 
     * @param int $id
     * @return JsonResponse
     */
    public function show($id): JsonResponse
    {
        try {
            $post = Post::findOrFail($id);

            return response()->json([
                'success' => true,
                'data' => $post
            ], 200);

        } catch (\Illuminate\Database\Eloquent\ModelNotFoundException $e) {
            return response()->json([
                'success' => false,
                'message' => 'Post not found'
            ], 404);
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching post',
                'error' => $e->getMessage()
            ], 500);
        }
    }

    /**
     * Get statistics about posts
     * 
     * @return JsonResponse
     */
    public function stats(): JsonResponse
    {
        try {
            $stats = [
                'total' => Post::count(),
                'information' => Post::where('classification', 'information')->count(),
                'incident' => Post::where('classification', 'incident')->count(),
                'latest_post' => Post::orderBy('post_date', 'desc')->first()?->post_date,
                'oldest_post' => Post::orderBy('post_date', 'asc')->first()?->post_date
            ];

            return response()->json([
                'success' => true,
                'data' => $stats
            ], 200);

        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching statistics',
                'error' => $e->getMessage()
            ], 500);
        }
    }
}
